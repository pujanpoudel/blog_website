/**
 * Table component - Single Source of Truth for all data tables
 * Wraps Material UI Table with consistent styling and features
 */

import React from 'react';
import {
    Table as MuiTable,
    TableBody,
    TableCell,
    TableContainer,
    TableHead,
    TableRow,
    TablePagination,
    Paper,
    TableSortLabel,
    Box,
} from '@mui/material';

export interface Column<T = any> {
    id: string;
    label: string;
    minWidth?: number;
    align?: 'left' | 'right' | 'center';
    format?: (value: any, row: T) => React.ReactNode;
    sortable?: boolean;
}

export interface TableProps<T = any> {
    columns: Column<T>[];
    rows: T[];
    idField?: string;
    page?: number;
    rowsPerPage?: number;
    totalRows?: number;
    onPageChange?: (page: number) => void;
    onRowsPerPageChange?: (rowsPerPage: number) => void;
    onSort?: (columnId: string, direction: 'asc' | 'desc') => void;
    sortBy?: string;
    sortDirection?: 'asc' | 'desc';
    loading?: boolean;
}

export function Table<T = any>({
    columns,
    rows,
    idField = 'id',
    page = 0,
    rowsPerPage = 10,
    totalRows,
    onPageChange,
    onRowsPerPageChange,
    onSort,
    sortBy,
    sortDirection = 'asc',
    loading = false,
}: TableProps<T>) {
    const handleChangePage = (_event: unknown, newPage: number) => {
        onPageChange?.(newPage);
    };

    const handleChangeRowsPerPage = (event: React.ChangeEvent<HTMLInputElement>) => {
        onRowsPerPageChange?.(parseInt(event.target.value, 10));
    };

    const handleRequestSort = (columnId: string) => {
        const isAsc = sortBy === columnId && sortDirection === 'asc';
        onSort?.(columnId, isAsc ? 'desc' : 'asc');
    };

    return (
        <Paper sx={{ width: '100%', overflow: 'hidden' }}>
            <TableContainer>
                <MuiTable stickyHeader>
                    <TableHead>
                        <TableRow>
                            {columns.map((column) => (
                                <TableCell
                                    key={column.id}
                                    align={column.align || 'left'}
                                    style={{ minWidth: column.minWidth }}
                                >
                                    {column.sortable && onSort ? (
                                        <TableSortLabel
                                            active={sortBy === column.id}
                                            direction={sortBy === column.id ? sortDirection : 'asc'}
                                            onClick={() => handleRequestSort(column.id)}
                                        >
                                            {column.label}
                                        </TableSortLabel>
                                    ) : (
                                        column.label
                                    )}
                                </TableCell>
                            ))}
                        </TableRow>
                    </TableHead>
                    <TableBody>
                        {loading ? (
                            <TableRow>
                                <TableCell colSpan={columns.length} align="center">
                                    <Box py={3}>Loading...</Box>
                                </TableCell>
                            </TableRow>
                        ) : rows.length === 0 ? (
                            <TableRow>
                                <TableCell colSpan={columns.length} align="center">
                                    <Box py={3}>No data available</Box>
                                </TableCell>
                            </TableRow>
                        ) : (
                            rows.map((row: any) => (
                                <TableRow hover key={row[idField]}>
                                    {columns.map((column) => {
                                        const value = row[column.id];
                                        return (
                                            <TableCell key={column.id} align={column.align || 'left'}>
                                                {column.format ? column.format(value, row) : value}
                                            </TableCell>
                                        );
                                    })}
                                </TableRow>
                            ))
                        )}
                    </TableBody>
                </MuiTable>
            </TableContainer>
            {onPageChange && (
                <TablePagination
                    rowsPerPageOptions={[10, 20, 50]}
                    component="div"
                    count={totalRows || rows.length}
                    rowsPerPage={rowsPerPage}
                    page={page}
                    onPageChange={handleChangePage}
                    onRowsPerPageChange={handleChangeRowsPerPage}
                />
            )}
        </Paper>
    );
}

export default Table;
