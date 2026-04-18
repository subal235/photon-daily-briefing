import { IMessageSDK } from './index'

const sdk = new IMessageSDK()

const AGENT_URL = 'http://localhost:8000/message'

console.log('🚀 Daily Briefing iMessage Agent is starting...')
console.log(`🔗 Connecting to agent logic at ${AGENT_URL}`)

await sdk.startWatching({
    onDirectMessage: async (msg) => {
        const text = msg.text()
        const senderId = msg.senderId()

        console.log(`📩 Received message from ${senderId}: "${text}"`)

        try {
            // Proxy message to Python Agent
            const response = await fetch(AGENT_URL, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    message: text,
                    userId: senderId
                })
            })

            if (!response.ok) {
                console.error('❌ Agent server error:', response.statusText)
                return
            }

            const data = (await response.json()) as { reply: string }
            
            if (data.reply) {
                console.log(`📤 Replying with briefing...`)
                await sdk.message(msg)
                    .replyText(data.reply)
                    .execute()
            }
        } catch (error) {
            console.error('❌ Failed to connect to Python Agent:', error)
        }
    },
})

process.on('SIGINT', async () => {
    console.log('\n🛑 Shutting down...')
    sdk.stopWatching()
    await sdk.close()
    process.exit(0)
})
