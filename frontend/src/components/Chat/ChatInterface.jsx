import React, { useState, useEffect, useRef } from 'react'
import { chatAPI } from '../../services/api'
import { useAuth } from '../../context/AuthContext'
import ChatMessage from './ChatMessage'
import ChatHistory from './ChatHistory'
import './ChatInterface.css'

const ChatInterface = () => {
  const [chats, setChats] = useState([])
  const [activeChat, setActiveChat] = useState(null)
  const [messages, setMessages] = useState([])
  const [inputMessage, setInputMessage] = useState('')
  const [loading, setLoading] = useState(false)
  const [sending, setSending] = useState(false)
  const messagesEndRef = useRef(null)

  const { user, logout } = useAuth()

  useEffect(() => {
    loadChats()
  }, [])

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  const loadChats = async () => {
    try {
      setLoading(true)
      const response = await chatAPI.getUserChats()
      setChats(response.data)
    } catch (error) {
      console.error('Error loading chats:', error)
    } finally {
      setLoading(false)
    }
  }

  const loadChat = async (chatId) => {
    try {
      setLoading(true)
      const response = await chatAPI.getChat(chatId)
      setMessages(response.data.messages || [])
      setActiveChat(chatId)
    } catch (error) {
      console.error('Error loading chat:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleNewChat = () => {
    setActiveChat(null)
    setMessages([])
  }

  const handleSendMessage = async (e) => {
    e.preventDefault()
    if (!inputMessage.trim() || sending) return

    const userMessage = inputMessage
    setInputMessage('')
    setSending(true)

    try {
      const response = await chatAPI.sendMessage(userMessage, activeChat)
      const { user_message, agent_message, chat_id } = response.data

      setMessages((prev) => [...prev, user_message, agent_message])

      if (!activeChat) {
        setActiveChat(chat_id)
        await loadChats()
      }
    } catch (error) {
      console.error('Error sending message:', error)
      alert('Failed to send message. Please try again.')
      setInputMessage(userMessage)
    } finally {
      setSending(false)
    }
  }

  return (
    <div className="chat-container">
      {/* Sidebar */}
      <div className="sidebar">
        <div className="user-info">
          <div className="avatar">
            {user?.full_name?.charAt(0).toUpperCase() || 'U'}
          </div>
          <div className="user-details">
            <div className="user-name">{user?.full_name}</div>
            <div className="user-email">{user?.email}</div>
          </div>
          <button className="logout-button" onClick={logout}>
            Logout
          </button>
        </div>

        <ChatHistory
          chats={chats}
          activeChat={activeChat}
          onChatSelect={loadChat}
          onNewChat={handleNewChat}
        />
      </div>

      {/* Main Chat Area */}
      <div className="chat-main">
        <h2 className="chat-header">{activeChat ? 'Chat' : 'New Chat'}</h2>

        <div className="chat-messages">
          {loading ? (
            <div className="loading">Loading messages...</div>
          ) : messages.length === 0 ? (
            <div className="welcome">
              <h3>Welcome to Sales Agent Chatbot!</h3>
              <p>Start a conversation by typing a message below.</p>
            </div>
          ) : (
            messages.map((message) => (
              <ChatMessage key={message.id} message={message} />
            ))
          )}

          {sending && (
            <div className="typing-indicator">
              <span></span>
              <span></span>
              <span></span>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>

        <form className="input-area" onSubmit={handleSendMessage}>
          <input
            type="text"
            value={inputMessage}
            onChange={(e) => setInputMessage(e.target.value)}
            placeholder="Type your message..."
            disabled={sending}
          />
          <button type="submit" disabled={sending || !inputMessage.trim()}>
            Send
          </button>
        </form>
      </div>
    </div>
  )
}

export default ChatInterface
