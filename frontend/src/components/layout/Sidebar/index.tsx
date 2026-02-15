/**
 * Sidebar - Navigation sidebar component
 * Enforces 3-click rule navigation
 */

import React from 'react';
import {
    Drawer,
    List,
    ListItem,
    ListItemButton,
    ListItemIcon,
    ListItemText,
    Collapse,
    Box,
    Typography,
    Divider,
} from '@mui/material';
import { ExpandLess, ExpandMore } from '@mui/icons-material';
import { useNavigate, useLocation } from 'react-router-dom';
import { spacing } from '../../../core/theme/spacing';
import { NAVIGATION } from '../../../core/constants/navigation';

export interface SidebarProps {
    open: boolean;
}

export const Sidebar: React.FC<SidebarProps> = ({ open }) => {
    const navigate = useNavigate();
    const location = useLocation();
    const [expandedItems, setExpandedItems] = React.useState<string[]>(['blogs']);

    const handleItemClick = (path: string, hasChildren: boolean, id: string) => {
        if (hasChildren) {
            setExpandedItems((prev) =>
                prev.includes(id) ? prev.filter((item) => item !== id) : [...prev, id]
            );
        } else {
            navigate(path);
        }
    };

    return (
        <Drawer
            variant="permanent"
            sx={{
                width: `${spacing.sidebarWidth}px`,
                flexShrink: 0,
                '& .MuiDrawer-paper': {
                    width: `${spacing.sidebarWidth}px`,
                    boxSizing: 'border-box',
                    pt: `${spacing.headerHeight}px`,
                },
            }}
        >
            <Box sx={{ p: '20px', width: '100%', boxSizing: 'border-box' }}>
                <Typography variant="h6" fontWeight="bold" sx={{ whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}>
                    Blog Platform
                </Typography>
                <Typography variant="caption" color="text.secondary" sx={{ display: 'block', whiteSpace: 'nowrap' }}>
                    Admin Dashboard
                </Typography>
            </Box>
            <Divider />
            <List>
                {NAVIGATION.map((item) => {
                    const Icon = item.icon;
                    const isExpanded = expandedItems.includes(item.id);
                    const isActive = location.pathname === item.path;
                    const hasChildren = item.children && item.children.length > 0;

                    return (
                        <React.Fragment key={item.id}>
                            <ListItem disablePadding>
                                <ListItemButton
                                    selected={isActive && !hasChildren}
                                    onClick={() => handleItemClick(item.path, hasChildren, item.id)}
                                >
                                    <ListItemIcon>
                                        <Icon />
                                    </ListItemIcon>
                                    <ListItemText primary={item.label} />
                                    {hasChildren && (isExpanded ? <ExpandLess /> : <ExpandMore />)}
                                </ListItemButton>
                            </ListItem>

                            {hasChildren && (
                                <Collapse in={isExpanded} timeout="auto" unmountOnExit>
                                    <List component="div" disablePadding>
                                        {item.children!.map((child) => {
                                            const ChildIcon = child.icon;
                                            const isChildActive = location.pathname === child.path;

                                            return (
                                                <ListItemButton
                                                    key={child.id}
                                                    sx={{ pl: 4 }}
                                                    selected={isChildActive}
                                                    onClick={() => navigate(child.path)}
                                                >
                                                    <ListItemIcon>
                                                        <ChildIcon fontSize="small" />
                                                    </ListItemIcon>
                                                    <ListItemText primary={child.label} />
                                                </ListItemButton>
                                            );
                                        })}
                                    </List>
                                </Collapse>
                            )}
                        </React.Fragment>
                    );
                })}
            </List>
        </Drawer>
    );
};

export default Sidebar;
