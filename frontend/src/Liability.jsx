import './Liability.css'
import { useState, useEffect } from 'react'
function Liability(){
    const [total, setTotal] = useState(0);
    useEffect(
        () => {
            console.log(`total updated to ${total}`)
        }, [total]
    )
    return(
        <>
            <div >
                <h1>Total Liabilities: {total}</h1>
            </div>
            <div className='LiabilityDiv'>
                <input className="inputLiability" type="text" placeholder="Liability Name"></input>
                <input className="inputLiability" type="text" placeholder="Amount"></input>
                <button onClick={
                    () => 
                        setTotal(total => total += 1)
                }>Add</button>
            </div>
        </>
    )
}

export default Liability