import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.jsx'
import { createBrowserRouter, RouterProvider } from "react-router-dom"
import Home from './pages/Home.jsx'
import Login from './pages/Login.jsx'
import OAuthCallbackPage from "@/pages/OAuthCallbackPage.jsx";

const router = createBrowserRouter([
    {path: '/', element: <App />},
    {path: '/home', element: <Home />},
    {path: '/login', element: <Login />},
    {path: '/auth/google', element: <OAuthCallbackPage />},
])
createRoot(document.getElementById('root')).render(
    <RouterProvider router={router} />
)