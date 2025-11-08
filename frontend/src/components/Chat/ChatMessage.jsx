import React from 'react'
import './ChatMessage.css'

const ChatMessage = ({ message }) => {
  const isUser = message.role === 'user'
  const timestamp = new Date(message.created_at).toLocaleTimeString([], {
    hour: '2-digit',
    minute: '2-digit',
  })

  return (
    <div className={`chat-message ${isUser ? 'user' : 'assistant'}`}>
      <div className="message-bubble">
        <div className="message-content">{message.content}</div>
        <div className="message-timestamp">{timestamp}</div>
      </div>
    </div>
  )
}

export default ChatMessage
