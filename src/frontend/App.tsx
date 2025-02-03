import { GestureHandlerRootView } from 'react-native-gesture-handler';  // Import GestureHandlerRootView
import { AuthProvider } from '@/context/auth';
import { UserProvider } from '@/context/user';
import RootLayout from '@/app/_layout';  // Make sure your layout is being wrapped

export default function App() {
  return (
    <GestureHandlerRootView style={{ flex: 1 }}>  {/* Wrap RootLayout with GestureHandlerRootView */}
      <AuthProvider>
        <UserProvider>
          <RootLayout />
        </UserProvider>
      </AuthProvider>
    </GestureHandlerRootView>
  );
}
