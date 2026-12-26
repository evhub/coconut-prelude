#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4545b479

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/base/inttree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Persistent maps from ints, for the data structures that need to change one
entry of a map in much less time than it takes to copy it (which is what
updating a frozendict does).

A tree is a crit-bit tree, like the big-endian Patricia trees of Haskell's
IntMap: None if it's empty, a leaf (key, value), or a branch (bit, zero, one)
between the keys that have a 0 at that bit and those that have a 1, where bit
is the highest one at which any of its keys differ. So it's at most as deep as
the keys have bits, and the functions here can recurse.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)


Tree = T.Any  #16 (line in Coconut source)

#: the bit at which negative numbers differ from the rest, higher than any other
_sign: int = 1 << 40  #19 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #19 (line in Coconut source)


def _highest_difference(a: int, b: int) -> int:  #22 (line in Coconut source)
    return _sign if a ^ b < 0 else (a ^ b).bit_length() - 1  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_highest_difference)  #22 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def _closest(key: int, tree: Tree) -> (_coconut.typing.Tuple[int, T.Any]):  #26 (line in Coconut source)
    """The leaf that key would be at, if it's in a nonempty tree."""  #27 (line in Coconut source)
    while True:  #26 (line in Coconut source)
        if len(tree) == 2:  #28 (line in Coconut source)
            return tree  #28 (line in Coconut source)
        try:  #28 (line in Coconut source)
            _coconut_tre_check_0 = _closest is _coconut_recursive_func_0  #28 (line in Coconut source)
        except _coconut.NameError:  #28 (line in Coconut source)
            _coconut_tre_check_0 = False  #28 (line in Coconut source)
        if _coconut_tre_check_0:  #28 (line in Coconut source)
            (key, tree,) = (key, tree[1 + (key >> tree[0] & 1)],)  #28 (line in Coconut source)
            continue  #28 (line in Coconut source)
        else:  #28 (line in Coconut source)
            return _coconut_tail_call_of(_closest)(key, tree[1 + (key >> tree[0] & 1)])  #28 (line in Coconut source)
        return None  #26 (line in Coconut source)


_coconut_recursive_func_0 = _closest  #26 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closest)  #26 (line in Coconut source)


def lookup(key: int, tree: Tree, default: T.Any=None) -> T.Any:  #31 (line in Coconut source)
    """The value of a key, or default."""  #32 (line in Coconut source)
    if tree is None:  #33 (line in Coconut source)
        return default  #34 (line in Coconut source)
    found, value = _closest(key, tree)  #35 (line in Coconut source)
    return value if found == key else default  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #31 (line in Coconut source)


def _join(bit: int, key: int, new: Tree, old: Tree) -> Tree:  #39 (line in Coconut source)
    return (bit, old, new) if key >> bit & 1 else (bit, new, old)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_join)  #39 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def _put(key: int, leaf: Tree, bit: int, tree: Tree) -> Tree:  #43 (line in Coconut source)
    """Put a leaf where its key differs from the others in the tree from bit down (or is that of a leaf)."""  #44 (line in Coconut source)
    if len(tree) == 2:  #45 (line in Coconut source)
        if tree[0] == key:  #46 (line in Coconut source)
            return leaf  #46 (line in Coconut source)
        return _coconut_tail_call_of(_join)(bit, key, leaf, tree)  #46 (line in Coconut source)
    at, zero, one = tree  #47 (line in Coconut source)
    if at < bit:  #48 (line in Coconut source)
        return _coconut_tail_call_of(_join)(bit, key, leaf, tree)  #49 (line in Coconut source)
    return (  #50 (line in Coconut source)
        (at, zero, _put(key, leaf, bit, one))  #51 (line in Coconut source)
        if key >> at & 1  #52 (line in Coconut source)
        else (at, _put(key, leaf, bit, zero), one))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #43 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def insert(key: int, value: T.Any, tree: Tree) -> Tree:  #57 (line in Coconut source)
    """Give a key a value, in place of any that it has."""  #58 (line in Coconut source)
    if tree is None:  #59 (line in Coconut source)
        return (key, value)  #59 (line in Coconut source)
    return _coconut_tail_call_of(_put)(  #59 (line in Coconut source)
        key, (key, value), _highest_difference(key, _closest(key, tree)[0]), tree)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #57 (line in Coconut source)


def delete(key: int, tree: Tree) -> Tree:  #64 (line in Coconut source)
    """Remove a key, if it's there."""  #65 (line in Coconut source)
    if tree is None or len(tree) == 2:  #66 (line in Coconut source)
        return None if tree is not None and tree[0] == key else tree  #67 (line in Coconut source)
    bit, zero, one = tree  #68 (line in Coconut source)
    kept = delete(key, one if key >> bit & 1 else zero)  #69 (line in Coconut source)
    if kept is None:  #70 (line in Coconut source)
        return zero if key >> bit & 1 else one  #71 (line in Coconut source)
    return (bit, zero, kept) if key >> bit & 1 else (bit, kept, one)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #64 (line in Coconut source)


def adjust(key: int, func: _coconut.typing.Callable[[T.Any], T.Any], tree: Tree) -> Tree:  #75 (line in Coconut source)
    """Change the value of a key, if it's there."""  #76 (line in Coconut source)
    if tree is None:  #77 (line in Coconut source)
        return None  #78 (line in Coconut source)
    if len(tree) == 2:  #79 (line in Coconut source)
        return (key, func(tree[1])) if tree[0] == key else tree  #80 (line in Coconut source)
    bit, zero, one = tree  #81 (line in Coconut source)
    return (  #82 (line in Coconut source)
        (bit, zero, adjust(key, func, one))  #83 (line in Coconut source)
        if key >> bit & 1  #84 (line in Coconut source)
        else (bit, adjust(key, func, zero), one))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #75 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def firstKey(tree: Tree) -> int:  #89 (line in Coconut source)
    """The least key of a nonempty tree."""  #90 (line in Coconut source)
    while True:  #89 (line in Coconut source)
        if len(tree) == 2:  #91 (line in Coconut source)
            return tree[0]  #91 (line in Coconut source)
        try:  #91 (line in Coconut source)
            _coconut_tre_check_0 = firstKey is _coconut_recursive_func_1  #91 (line in Coconut source)
        except _coconut.NameError:  #91 (line in Coconut source)
            _coconut_tre_check_0 = False  #91 (line in Coconut source)
        if _coconut_tre_check_0:  #91 (line in Coconut source)
            (tree,) = (tree[2 if tree[0] == _sign else 1],)  #91 (line in Coconut source)
            continue  #91 (line in Coconut source)
        else:  #91 (line in Coconut source)
            return _coconut_tail_call_of(firstKey)(tree[2 if tree[0] == _sign else 1])  #91 (line in Coconut source)
        return None  #89 (line in Coconut source)


_coconut_recursive_func_1 = firstKey  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstKey)  #89 (line in Coconut source)


def items(tree: Tree) -> T.List[(_coconut.typing.Tuple[int, T.Any])]:  #94 (line in Coconut source)
    """The keys and their values, in order."""  #95 (line in Coconut source)
    if tree is None:  #96 (line in Coconut source)
        return []  #97 (line in Coconut source)
    if len(tree) == 2:  #98 (line in Coconut source)
        return [tree,]  #99 (line in Coconut source)
    bit, zero, one = tree  #100 (line in Coconut source)
    return items(one) + items(zero) if bit == _sign else items(zero) + items(one)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(items)  #94 (line in Coconut source)


def mapWithKey(func: _coconut.typing.Callable[[int, T.Any], T.Any], tree: Tree) -> Tree:  #104 (line in Coconut source)
    """Change every value."""  #105 (line in Coconut source)
    if tree is None:  #106 (line in Coconut source)
        return None  #107 (line in Coconut source)
    if len(tree) == 2:  #108 (line in Coconut source)
        return (tree[0], func(*tree))  #109 (line in Coconut source)
    bit, zero, one = tree  #110 (line in Coconut source)
    return (bit, mapWithKey(func, zero), mapWithKey(func, one))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithKey)  #104 (line in Coconut source)


def _build(leaves: T.List[(_coconut.typing.Tuple[int, T.Any])], start: int, end: int) -> Tree:  #114 (line in Coconut source)
    """The tree of leaves[start:end], sorted and with different keys."""  #115 (line in Coconut source)
    first, last = leaves[start][0], leaves[end - 1][0]  #116 (line in Coconut source)
    if first == last:  #117 (line in Coconut source)
        return leaves[start]  #118 (line in Coconut source)
    bit = _highest_difference(first, last)  #119 (line in Coconut source)
    middle = _split(leaves, bit, last >> bit & 1, start, end - 1)  #120 (line in Coconut source)
    halves = (_build(leaves, start, middle), _build(leaves, middle, end))  #121 (line in Coconut source)
    return (bit, *halves[::-1]) if bit == _sign else (bit, *halves)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build)  #114 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _split(  #125 (line in Coconut source)
    leaves: T.List[(_coconut.typing.Tuple[int, T.Any])],  #126 (line in Coconut source)
    bit: int,  #127 (line in Coconut source)
    side: int,  #128 (line in Coconut source)
    low: int,  #129 (line in Coconut source)
    high: int  #130 (line in Coconut source)
    ) -> int:  #131 (line in Coconut source)
    """The index of the first leaf on the side of the last one, by binary search."""  #132 (line in Coconut source)
    while True:  #125 (line in Coconut source)
        if low == high:  #133 (line in Coconut source)
            return low  #134 (line in Coconut source)
        middle = (low + high) // 2  #135 (line in Coconut source)
        if leaves[middle][0] >> bit & 1 == side:  #137 (line in Coconut source)
            try:  #137 (line in Coconut source)
                _coconut_tre_check_0 = _split is _coconut_recursive_func_2  #137 (line in Coconut source)
            except _coconut.NameError:  #137 (line in Coconut source)
                _coconut_tre_check_0 = False  #137 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #137 (line in Coconut source)
                (leaves, bit, side, low, high,) = (leaves, bit, side, low, middle,)  #137 (line in Coconut source)
                continue  #137 (line in Coconut source)
            else:  #137 (line in Coconut source)
                return _coconut_tail_call_of(_split)(leaves, bit, side, low, middle)  #137 (line in Coconut source)
        try:  #138 (line in Coconut source)
            _coconut_tre_check_0 = _split is _coconut_recursive_func_2  #138 (line in Coconut source)
        except _coconut.NameError:  #138 (line in Coconut source)
            _coconut_tre_check_0 = False  #138 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #138 (line in Coconut source)
            (leaves, bit, side, low, high,) = (leaves, bit, side, middle + 1, high,)  #138 (line in Coconut source)
            continue  #138 (line in Coconut source)
        else:  #138 (line in Coconut source)
            return _coconut_tail_call_of(_split)(leaves, bit, side, middle + 1, high)  #138 (line in Coconut source)
        return None  #125 (line in Coconut source)


_coconut_recursive_func_2 = _split  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #125 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def fromDict(xs: T.Mapping[int, T.Any]) -> Tree:  #142 (line in Coconut source)
    """The tree with the same keys and values as a dict, in less time than inserting them."""  #143 (line in Coconut source)
    if xs:  #144 (line in Coconut source)
        return _coconut_tail_call_of(_build)(sorted(xs.items(), key=_coconut.operator.itemgetter((0))), 0, len(xs))  #144 (line in Coconut source)
    return None  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromDict)  #142 (line in Coconut source)


__all__ = [  #147 (line in Coconut source)
    "Tree",  #148 (line in Coconut source)
    "lookup",  #149 (line in Coconut source)
    "insert",  #150 (line in Coconut source)
    "delete",  #151 (line in Coconut source)
    "adjust",  #152 (line in Coconut source)
    "firstKey",  #153 (line in Coconut source)
    "items",  #154 (line in Coconut source)
    "mapWithKey",  #155 (line in Coconut source)
    "fromDict"]  #156 (line in Coconut source)
