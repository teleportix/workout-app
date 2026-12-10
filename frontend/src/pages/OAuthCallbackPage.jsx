import { Skeleton } from "@/components/ui/skeleton.jsx"
import {useEffect} from "react";
import axios from "axios";


export default function GoogleCallbackPage() {
    useEffect(() => {
        const queryParams = new URLSearchParams(window.location.search)

        const code = queryParams.get("code")

        if (code) {
            axios.post(`${import.meta.env.VITE_API_URL}`, code)
        } else {

        }
    }, []);
}