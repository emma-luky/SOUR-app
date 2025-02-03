import { useEffect, useState } from "react";
import { getCart } from "@/components/GetCart";
import { useUser } from "@/context/user";
import { useApi } from "@/context/api";
import { ActivityIndicator, FlatList, View, Text, Alert } from "react-native";
import { cartPageStyle } from "@/constants/Styles";
import { CartItem } from "@/components/CartItem";
import { Post } from "@/constants/Types";

export default function CartScreen() {
    const [cart, setCart] = useState<Post[]>([]);
    const [loading, setLoading] = useState(true);
    const { user } = useUser();
    const api = useApi();

    useEffect(() => {
        const fetchCart = async () => {
            console.log("fetchCart function called");
            setLoading(true);

            if (!user || !user.id) {
                console.warn("User not logged in or missing ID.");
                Alert.alert("Error", "Please log in to view your cart.");
                setLoading(false);
                return;
            }

            try {
                console.log("Calling getCart...");
                const cartData = await getCart({ ...user, id: user.id.toString() }, api);
                console.log("Cart data received:", cartData);

                if (cartData) {
                    setCart(cartData);
                }
            } catch (error) {
                console.error("Error fetching cart:", error);
            } finally {
                setLoading(false);
            }
        };

        fetchCart();
    }, [user]);

    if (loading) {
        return (
            <View style={cartPageStyle.loaderContainer}>
                <ActivityIndicator size="large" color="#0000ff" />
            </View>
        );
    }

    if (!cart || cart.length === 0) {
        return (
            <View style={cartPageStyle.emptyContainer}>
                <Text style={cartPageStyle.emptyText}>Your cart is empty!</Text>
            </View>
        );
    }

    return (
        <View style={cartPageStyle.container}>
            <FlatList
                data={cart}
                keyExtractor={(item) => item.id.toString()}
                renderItem={({ item }) => <CartItem item={item} />}
                contentContainerStyle={cartPageStyle.list}
            />
        </View>
    );
}
