import React from 'react'
import './ChatHistory.css'

const ChatHistory = ({ chats, activeChat, onChatSelect, onNewChat }) => {
  const formatDate = (dateString) => {
    const date = new Date(dateString)
    const today = new Date()
    const yesterday = new Date(today)
    yesterday.setDate(yesterday.getDate() - 1)

    if (date.toDateString() === today.toDateString()) return 'Today'
    if (date.toDateString() === yesterday.toDateString()) return 'Yesterday'
    return date.toLocaleDateString()
  }

  return (
    <div className="chat-history">
      <button className="new-chat-button" onClick={onNewChat}>
        <span className="plus-icon">+</span> New Chat
      </button>

      <div className="chat-list">
        {chats.length === 0 ? (
          <div className="no-chats">No previous chats</div>
        ) : (
          chats.map((chat) => (
            <div
              key={chat.id}
              className={`chat-item ${activeChat === chat.id ? 'active' : ''}`}
              onClick={() => onChatSelect(chat.id)}
            >
              <div className="chat-title">{chat.title}</div>
              <div className="chat-date">{formatDate(chat.updated_at)}</div>
            </div>
          ))
        )}
      </div>
    </div>
  )
}

export default ChatHistory
