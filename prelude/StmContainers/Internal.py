#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd1a439b4

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../prelude-source/StmContainers/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
StmContainers.Internal: the hash table that StmContainers' containers are.

It's a tree with a TVar at each node, so that transactions that change
different parts of it don't get in each other's way: one that's waiting
because of what isn't in the table (with retry) is only woken up by changes
near there. A node is None if there's nothing in it, a _Leaf of the elements
whose keys have the same hash, or a _Branch on the next bits of the hash.

The functions here take the log of the transaction that they're part of (see
Control.Monad.STM), since going through STM at each level would take much
longer. A table is given with the function that gets an element's key.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)

from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #19 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #19 (line in Coconut source)
from prelude.Control.Monad.STM import _read  #19 (line in Coconut source)
from prelude.DeferredFolds.UnfoldlM import UnfoldlM  #20 (line in Coconut source)
from prelude.DeferredFolds.UnfoldlM import foldable  #20 (line in Coconut source)
from prelude.Focus import Change  #21 (line in Coconut source)
from prelude.Focus import Focus  #21 (line in Coconut source)
from prelude.Focus import Leave  #21 (line in Coconut source)
from prelude.Focus import Remove  #21 (line in Coconut source)
from prelude.Focus import Set  #21 (line in Coconut source)
from prelude.ListT import ListT  #22 (line in Coconut source)
from prelude.ListT import fromFoldable  #22 (line in Coconut source)


class _Leaf(_coconut.typing.NamedTuple("_Leaf", [("hashed", 'int'), ("elements", 'T.Tuple[T.Any, ...]')])):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('hashed', 'elements')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        hashed: int  #25 (line in Coconut source)
        elements: T.Tuple[T.Any, ...]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hashed, elements,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hashed', 'elements'))  #25 (line in Coconut source)
class _Branch(_coconut.typing.NamedTuple("_Branch", [("children", 'T.Mapping[int, TVar[T.Any]]')])):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('children',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        children: T.Mapping[int, TVar[T.Any]]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (children,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('children',))  #26 (line in Coconut source)


#: how many bits of the hash each level of the tree is for
_bits = 4  #30 (line in Coconut source)


def hashOf(key: T.Any) -> int:  #33 (line in Coconut source)
    return hash(key) % 2**64  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashOf)  #33 (line in Coconut source)


def _child(hashed: int, depth: int) -> int:  #36 (line in Coconut source)
    return hashed >> depth * _bits & 2**_bits - 1  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_child)  #36 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def _find(root: TVar[T.Any], hashed: int, log: T.Any, depth: int=0) -> (_coconut.typing.Tuple[TVar[T.Any], T.Any, int]):  #39 (line in Coconut source)
    """The node that something with a hash would be at, or the branch that has none for it, and how deep that is."""  #40 (line in Coconut source)
    while True:  #39 (line in Coconut source)
        node = _read(root, log)  #41 (line in Coconut source)
        _coconut_case_match_to_0 = node  #42 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_match_set_name_children = _coconut_sentinel  #43 (line in Coconut source)
            children = _coconut_sentinel  #43 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Branch):  #43 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Branch and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Branch, '_Branch', 1)  #43 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #43 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_0[0]  #43 (line in Coconut source)
                _coconut_case_match_check_0 = True  #43 (line in Coconut source)
        if _coconut_case_match_check_0:  #43 (line in Coconut source)
            children = _coconut_match_set_name_children  #43 (line in Coconut source)
        if _coconut_case_match_check_0 and not (_child(hashed, depth) in children):  #43 (line in Coconut source)
            _coconut_case_match_check_0 = False  #43 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                assert _child(hashed, depth) in children  #43 (line in Coconut source)
            try:  #44 (line in Coconut source)
                _coconut_tre_check_0 = _find is _coconut_recursive_func_0  #44 (line in Coconut source)
            except _coconut.NameError:  #44 (line in Coconut source)
                _coconut_tre_check_0 = False  #44 (line in Coconut source)
            if _coconut_tre_check_0:  #44 (line in Coconut source)
                (root, hashed, log, depth,) = (children[_child(hashed, depth)], hashed, log, depth + 1,)  #44 (line in Coconut source)
                continue  #44 (line in Coconut source)
            else:  #44 (line in Coconut source)
                return _coconut_tail_call_of(_find)(children[_child(hashed, depth)], hashed, log, depth + 1)  #44 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #45 (line in Coconut source)
            return (root, node, depth)  #46 (line in Coconut source)
        return None  #39 (line in Coconut source)

_coconut_recursive_func_0 = _find  #39 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #39 (line in Coconut source)


if TYPE_CHECKING:  #49 (line in Coconut source)
    def _elements_at(node: T.Any, hashed: int) -> T.Tuple[T.Any, ...]:  #49 (line in Coconut source)

        _coconut_case_item_0 = node  #51 (line in Coconut source)
        if _coconut.bool():  #51 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Leaf)  #51 (line in Coconut source)
            at = _coconut_case_item_0.hashed  #51 (line in Coconut source)
            elements = _coconut_case_item_0.elements  #51 (line in Coconut source)
            if at == hashed:  #51 (line in Coconut source)
                return elements  #51 (line in Coconut source)
        return ()  #52 (line in Coconut source)


else:  #49 (line in Coconut source)
    @_coconut_match_params('1 node, hashed', {"node": 'T.Any', "hashed": 'int', "return": 'T.Tuple[T.Any, ...]'})  #49 (line in Coconut source)
    def _elements_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #49 (line in Coconut source)
        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("hashed" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #51 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("hashed")  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, _Leaf):  #51 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is _Leaf and _coconut.len(_coconut_match_temp_1) == 2 else _coconut_match_data_fields(_coconut_match_temp_1, _Leaf, '_Leaf', 2)  #51 (line in Coconut source)
                    _coconut_match_set_name_hashed = _coconut_match_temp_2  #51 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #51 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_temp_3[0]  #51 (line in Coconut source)
                        _coconut_match_set_name_elements = _coconut_match_temp_3[1]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                at = _coconut_match_set_name_at  #51 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #51 (line in Coconut source)
                hashed = _coconut_match_set_name_hashed  #51 (line in Coconut source)
                if at == hashed:  #51 (line in Coconut source)

                    return elements  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut_match_check_0 = False  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 2:  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)

                return ()  #52 (line in Coconut source)



        if _coconut_match_check_0 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _elements_at:', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




@_coconut_tco  #55 (line in Coconut source)
def find(  #55 (line in Coconut source)
    key_of: _coconut.typing.Callable[[T.Any], T.Any],  #56 (line in Coconut source)
    key: T.Any,  #57 (line in Coconut source)
    root: TVar[T.Any],  #58 (line in Coconut source)
    log: T.Any  #59 (line in Coconut source)
    ) -> Maybe[T.Any]:  #60 (line in Coconut source)
    """The element with a key."""  #61 (line in Coconut source)
    return _coconut_tail_call_of(_with_key)(key_of, key, _elements_at(_find(root, hashOf(key), log)[1], hashOf(key)))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #55 (line in Coconut source)


def _with_key(key_of: _coconut.typing.Callable[[T.Any], T.Any], key: T.Any, elements: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #65 (line in Coconut source)
    return next((Just(x) for x in elements if key_of(x) == key), nothing)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_key)  #65 (line in Coconut source)


if TYPE_CHECKING:  #69 (line in Coconut source)
    def _with_leaf(node: T.Any, leaf: _Leaf, depth: int) -> T.Any:  #69 (line in Coconut source)
        """A node with a leaf added to it."""  #69 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #69 (line in Coconut source)
            if node is None or _coconut.isinstance(node, _Leaf) or _coconut.isinstance(node, _Branch):  #69 (line in Coconut source)
                pass  #69 (line in Coconut source)
            else:  #69 (line in Coconut source)
                _coconut.match_must_be_total(node)  #69 (line in Coconut source)
        if node is None:  #72 (line in Coconut source)
            return leaf  #72 (line in Coconut source)
        _coconut_case_item_1 = node  #73 (line in Coconut source)
        if _coconut.bool():  #73 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Leaf)  #73 (line in Coconut source)
            _coconut_case_hashed_0 = _coconut_case_item_1.hashed  #73 (line in Coconut source)
            if _coconut_case_hashed_0 == leaf.hashed:  #73 (line in Coconut source)
                return leaf  #73 (line in Coconut source)
        _coconut_case_item_2 = node  #74 (line in Coconut source)
        if _coconut.bool():  #75 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _Leaf)  #75 (line in Coconut source)
            _coconut_case_hashed_1 = _coconut_case_item_2.hashed  #75 (line in Coconut source)
            _coconut_case_elements_0 = _coconut_case_item_2.elements  #75 (line in Coconut source)
            if _child(_coconut_case_hashed_1, depth) == _child(leaf.hashed, depth):  #77 (line in Coconut source)
                return _Branch({  #79 (line in Coconut source)
                        _child(_coconut_case_hashed_1, depth): TVar(  #81 (line in Coconut source)
                            _with_leaf(_Leaf(_coconut_case_hashed_1, _coconut_case_elements_0), leaf, depth + 1))})  #82 (line in Coconut source)
        if _coconut.isinstance(node, _Leaf):  #86 (line in Coconut source)
            _coconut_case_hashed_2 = node.hashed  #86 (line in Coconut source)
            _coconut_case_elements_1 = node.elements  #86 (line in Coconut source)
            return _Branch({  #86 (line in Coconut source)
                _child(_coconut_case_hashed_2, depth): TVar(_Leaf(_coconut_case_hashed_2, _coconut_case_elements_1)),  #87 (line in Coconut source)
                _child(leaf.hashed, depth): TVar(leaf)})  #88 (line in Coconut source)
        if _coconut.isinstance(node, _Branch):  #90 (line in Coconut source)
            children = node.children  #90 (line in Coconut source)
            return _Branch(  #90 (line in Coconut source)
                {**children, _child(leaf.hashed, depth): TVar(leaf)})  #91 (line in Coconut source)


        raise _coconut.NotImplementedError  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_match_params('1 node, leaf, depth', {"node": 'T.Any', "leaf": '_Leaf', "depth": 'int', "return": 'T.Any'})  #69 (line in Coconut source)
    def _with_leaf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """A node with a leaf added to it."""  #69 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #69 (line in Coconut source)
        if not _coconut_match_check_1:  #72 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("leaf" not in _coconut_match_kwargs):  #72 (line in Coconut source)
                if _coconut_match_args[0] is None:  #72 (line in Coconut source)
                    _coconut_match_set_name_leaf = _coconut_match_args[1]  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_1 = True  #72 (line in Coconut source)
            if _coconut_match_check_1:  #72 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #72 (line in Coconut source)

                return leaf  #72 (line in Coconut source)

        if not _coconut_match_check_1:  #73 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("leaf" not in _coconut_match_kwargs):  #73 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #73 (line in Coconut source)
                _coconut_match_set_name_leaf = _coconut_match_args[1]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Leaf):  #73 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Leaf and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, _Leaf, '_Leaf', 2)  #73 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #73 (line in Coconut source)
                        _coconut_match_set_name_hashed = _coconut_match_temp_5[0]  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_1 = True  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)
                hashed = _coconut_match_set_name_hashed  #73 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #73 (line in Coconut source)
                if hashed == leaf.hashed:  #73 (line in Coconut source)

                    return leaf  #73 (line in Coconut source)
                else:  #73 (line in Coconut source)
                    _coconut_match_check_1 = False  #73 (line in Coconut source)

        if not _coconut_match_check_1:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("leaf" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("depth" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaf")  #74 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("depth")  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Leaf):  #74 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Leaf and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, _Leaf, '_Leaf', 2)  #74 (line in Coconut source)
                    _coconut_match_set_name_leaf = _coconut_match_temp_7  #74 (line in Coconut source)
                    _coconut_match_set_name_depth = _coconut_match_temp_8  #74 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_hashed = _coconut_match_temp_9[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_elements = _coconut_match_temp_9[1]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_1 = True  #74 (line in Coconut source)
            if _coconut_match_check_1:  #74 (line in Coconut source)
                hashed = _coconut_match_set_name_hashed  #74 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #74 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #74 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #74 (line in Coconut source)
                if _child(hashed, depth) == _child(leaf.hashed, depth):  #77 (line in Coconut source)

                    return _Branch({  #79 (line in Coconut source)
                            _child(hashed, depth): TVar(  #81 (line in Coconut source)
                                _with_leaf(_Leaf(hashed, elements), leaf, depth + 1))})  #82 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut_match_check_1 = False  #74 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("leaf" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("depth" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaf")  #86 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("depth")  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _Leaf):  #86 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Leaf and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, _Leaf, '_Leaf', 2)  #86 (line in Coconut source)
                    _coconut_match_set_name_leaf = _coconut_match_temp_11  #86 (line in Coconut source)
                    _coconut_match_set_name_depth = _coconut_match_temp_12  #86 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_hashed = _coconut_match_temp_13[0]  #86 (line in Coconut source)
                        _coconut_match_set_name_elements = _coconut_match_temp_13[1]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_1 = True  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                hashed = _coconut_match_set_name_hashed  #86 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #86 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #86 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #86 (line in Coconut source)

                return _Branch({  #86 (line in Coconut source)
                    _child(hashed, depth): TVar(_Leaf(hashed, elements)),  #87 (line in Coconut source)
                    _child(leaf.hashed, depth): TVar(leaf)})  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("leaf" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("depth" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaf")  #90 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("depth")  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _Branch):  #90 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Branch and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, _Branch, '_Branch', 1)  #90 (line in Coconut source)
                    _coconut_match_set_name_leaf = _coconut_match_temp_15  #90 (line in Coconut source)
                    _coconut_match_set_name_depth = _coconut_match_temp_16  #90 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_17[0]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                children = _coconut_match_set_name_children  #90 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #90 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #90 (line in Coconut source)

                return _Branch(  #90 (line in Coconut source)
                    {**children, _child(leaf.hashed, depth): TVar(leaf)})  #91 (line in Coconut source)



        if _coconut_match_check_1 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_leaf:', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




def put(key_of: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any, root: TVar[T.Any], log: T.Any) -> T.Any:  #95 (line in Coconut source)
    """The log after adding an element, in place of any that has its key."""  #96 (line in Coconut source)
    key = key_of(x)  #97 (line in Coconut source)
    hashed = hashOf(key)  #98 (line in Coconut source)
    tvar, node, depth = _find(root, hashed, log)  #99 (line in Coconut source)
    others = tuple((y for y in _elements_at(node, hashed) if key_of(y) != key))  #100 (line in Coconut source)
    return {**log, tvar: _with_leaf(node, _Leaf(hashed, (*others, x)), depth)}  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #95 (line in Coconut source)


def remove(key_of: _coconut.typing.Callable[[T.Any], T.Any], key: T.Any, root: TVar[T.Any], log: T.Any) -> T.Any:  #104 (line in Coconut source)
    """The log after removing the element with a key."""  #105 (line in Coconut source)
    tvar, node, _ = _find(root, hashOf(key), log)  #106 (line in Coconut source)
    elements = _elements_at(node, hashOf(key))  #107 (line in Coconut source)
    others = tuple((y for y in elements if key_of(y) != key))  #108 (line in Coconut source)
    return (  #109 (line in Coconut source)
        log  #110 (line in Coconut source)
        if len(others) == len(elements)  #111 (line in Coconut source)
        else {**log, tvar: _Leaf(hashOf(key), others) if others else None})  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(remove)  #104 (line in Coconut source)


if TYPE_CHECKING:  #116 (line in Coconut source)
    def _elements(read: _coconut.typing.Callable[[TVar[T.Any]], T.Any], node: T.Any) -> _coconut.typing.Iterable[T.Any]:  #116 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #116 (line in Coconut source)
            if node is None or _coconut.isinstance(node, _Leaf) or _coconut.isinstance(node, _Branch):  #116 (line in Coconut source)
                pass  #116 (line in Coconut source)
            else:  #116 (line in Coconut source)
                _coconut.match_must_be_total(node)  #116 (line in Coconut source)
        if node is None:  #118 (line in Coconut source)
            return ()  #118 (line in Coconut source)
        if _coconut.isinstance(node, _Leaf):  #119 (line in Coconut source)
            elements = node.elements  #119 (line in Coconut source)
            return elements  #119 (line in Coconut source)
        if _coconut.isinstance(node, _Branch):  #120 (line in Coconut source)
            children = node.children  #120 (line in Coconut source)
            return (x for i in sorted(children) for x in _elements(read, read(children[i])))  #121 (line in Coconut source)


        raise _coconut.NotImplementedError  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    @_coconut_match_params('2 read, node', {"read": '_coconut.typing.Callable[[TVar[T.Any]], T.Any]', "node": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #116 (line in Coconut source)
    def _elements(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        if not _coconut_match_check_2:  #118 (line in Coconut source)
            if _coconut_match_args_len == 2:  #118 (line in Coconut source)
                if _coconut_match_args[1] is None:  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_2 = True  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)

                return ()  #118 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            if _coconut_match_args_len == 2:  #119 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _Leaf):  #119 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Leaf and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, _Leaf, '_Leaf', 2)  #119 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_elements = _coconut_match_temp_19[1]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_2 = True  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #119 (line in Coconut source)

                return elements  #119 (line in Coconut source)

        if not _coconut_match_check_2:  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("read" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_set_name_read = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, _Branch):  #120 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is _Branch and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, _Branch, '_Branch', 1)  #120 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_21[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_2 = True  #120 (line in Coconut source)
            if _coconut_match_check_2:  #120 (line in Coconut source)
                read = _coconut_match_set_name_read  #120 (line in Coconut source)
                children = _coconut_match_set_name_children  #120 (line in Coconut source)

                return (x for i in sorted(children) for x in _elements(read, read(children[i])))  #121 (line in Coconut source)



        if _coconut_match_check_2 is False:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _elements:', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)




@_coconut_tco  #124 (line in Coconut source)
def newTable() -> STM[TVar[T.Any]]:  #124 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: (TVar(None), log))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTable)  #124 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def newTableIO() -> IO[TVar[T.Any]]:  #127 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: TVar(None))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTableIO)  #127 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def nullTable(root: TVar[T.Any]) -> STM[bool]:  #130 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: (not any((True for _ in _elements(_coconut_complex_partial(_read, {1: log}, 2, ()), _read(root, log)))), log))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullTable)  #130 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def allElements(root: TVar[T.Any]) -> STM[T.List[T.Any]]:  #134 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: (list(_elements(_coconut_complex_partial(_read, {1: log}, 2, ()), _read(root, log))), log))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allElements)  #134 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def sizeTable(root: TVar[T.Any]) -> STM[int]:  #138 (line in Coconut source)
    return _coconut_tail_call_of(allElements(root).__fmap__)(len)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizeTable)  #138 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def lookupTable(  #141 (line in Coconut source)
    key_of: _coconut.typing.Callable[[T.Any], T.Any],  #142 (line in Coconut source)
    key: T.Any,  #143 (line in Coconut source)
    root: TVar[T.Any]  #144 (line in Coconut source)
    ) -> STM[Maybe[T.Any]]:  #145 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: (find(key_of, key, root, log), log))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupTable)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def insertTable(key_of: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any, root: TVar[T.Any]) -> STM[T.Any]:  #149 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: ((), put(key_of, x, root, log)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertTable)  #149 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def deleteTable(key_of: _coconut.typing.Callable[[T.Any], T.Any], key: T.Any, root: TVar[T.Any]) -> STM[T.Any]:  #153 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: ((), remove(key_of, key, root, log)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteTable)  #153 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def resetTable(root: TVar[T.Any]) -> STM[T.Any]:  #157 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: ((), {**log, root: None}))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resetTable)  #157 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def _changeTable(key_of: _coconut.typing.Callable[[T.Any], T.Any], key: T.Any, root: TVar[T.Any], change: Change[T.Any]) -> STM[T.Any]:  #160 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #160 (line in Coconut source)
            if _coconut.isinstance(change, _coconut.unhandled_data_type(Leave, 0)[0] or Leave) or _coconut.isinstance(change, _coconut.unhandled_data_type(Remove, 0)[0] or Remove) or _coconut.isinstance(change, _coconut.unhandled_data_type(Set, 1)[0] or Set):  #160 (line in Coconut source)
                pass  #160 (line in Coconut source)
            else:  #160 (line in Coconut source)
                _coconut.match_must_be_total(change)  #160 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Leave, 'Leave', 0)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Remove, 'Remove', 0)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Set, 'Set', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Leave, _coconut.typing.cast(Leave, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #167 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_0):  #167 (line in Coconut source)
            return STM(lambda log: ((), log))  #167 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Remove, _coconut.typing.cast(Remove, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #168 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_1):  #168 (line in Coconut source)
            return deleteTable(key_of, key, root)  #168 (line in Coconut source)
        if _coconut.isinstance(change, Set):  #169 (line in Coconut source)
            x = _coconut.fields_of(Set)(change)[0]  #169 (line in Coconut source)
            return insertTable(key_of, x, root)  #169 (line in Coconut source)


        raise _coconut.NotImplementedError  #160 (line in Coconut source)
else:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    @_coconut_match_params('4 key_of, key, root, change', {"key_of": '_coconut.typing.Callable[[T.Any], T.Any]', "key": 'T.Any', "root": 'TVar[T.Any]', "change": 'Change[T.Any]', "return": 'STM[T.Any]'})  #161 (line in Coconut source)
    def _changeTable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        if not _coconut_match_check_3:  #167 (line in Coconut source)
            if _coconut_match_args_len == 4:  #167 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[3]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Leave):  #167 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Leave, 'Leave', 0)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_3 = True  #167 (line in Coconut source)
            if _coconut_match_check_3:  #167 (line in Coconut source)

                return _coconut_tail_call_of(STM)(lambda log: ((), log))  #167 (line in Coconut source)

        if not _coconut_match_check_3:  #168 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("key_of" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("root" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                _coconut_match_set_name_key_of = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #168 (line in Coconut source)
                _coconut_match_set_name_root = _coconut_match_args[2]  #168 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[3]  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Remove):  #168 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Remove, 'Remove', 0)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_3 = True  #168 (line in Coconut source)
            if _coconut_match_check_3:  #168 (line in Coconut source)
                key_of = _coconut_match_set_name_key_of  #168 (line in Coconut source)
                key = _coconut_match_set_name_key  #168 (line in Coconut source)
                root = _coconut_match_set_name_root  #168 (line in Coconut source)

                return _coconut_tail_call_of(deleteTable)(key_of, key, root)  #168 (line in Coconut source)

        if not _coconut_match_check_3:  #169 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("key_of" not in _coconut_match_kwargs) and ("root" not in _coconut_match_kwargs):  #169 (line in Coconut source)
                _coconut_match_set_name_key_of = _coconut_match_args[0]  #169 (line in Coconut source)
                _coconut_match_set_name_root = _coconut_match_args[2]  #169 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Set):  #169 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Set, 'Set', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[0]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_3 = True  #169 (line in Coconut source)
            if _coconut_match_check_3:  #169 (line in Coconut source)
                key_of = _coconut_match_set_name_key_of  #169 (line in Coconut source)
                root = _coconut_match_set_name_root  #169 (line in Coconut source)
                x = _coconut_match_set_name_x  #169 (line in Coconut source)

                return _coconut_tail_call_of(insertTable)(key_of, x, root)  #169 (line in Coconut source)



        if _coconut_match_check_3 is False:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changeTable:', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)




@_coconut_tco  #172 (line in Coconut source)
def focusTable(  #172 (line in Coconut source)
    key_of: _coconut.typing.Callable[[T.Any], T.Any],  #173 (line in Coconut source)
    focus: Focus[T.Any, T.Any],  #174 (line in Coconut source)
    key: T.Any,  #175 (line in Coconut source)
    root: TVar[T.Any]  #176 (line in Coconut source)
    ) -> STM[T.Any]:  #177 (line in Coconut source)
    """Runs a focus on the element with a key, and makes the change that it results in."""  #178 (line in Coconut source)
    return _coconut_tail_call_of(lookupTable(key_of, key, root).__bind__(  #179 (line in Coconut source)
        lambda found: focus.present(found.x) if (isinstance)(found, Just) else focus.absent  #180 (line in Coconut source)
        ).__bind__)(lambda done: _changeTable(key_of, key, root, done[1]).__fmap__(const(done[0])))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(focusTable)  #172 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def unfoldTable(root: TVar[T.Any]) -> UnfoldlM[T.Any, T.Any]:  #184 (line in Coconut source)
    return _coconut_tail_call_of(UnfoldlM)(  #185 (line in Coconut source)
        lambda step, acc: allElements(root).__bind__(lambda xs: foldable(xs).run(step, acc)))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldTable)  #184 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def listTable(root: TVar[T.Any]) -> ListT[T.Any, T.Any]:  #190 (line in Coconut source)
    return _coconut_tail_call_of(ListT.__lift__(allElements(root)).__bind__)(fromFoldable)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listTable)  #190 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def listTableIO(root: TVar[T.Any]) -> ListT[T.Any, T.Any]:  #194 (line in Coconut source)
    return _coconut_tail_call_of(ListT.__lift__(IO(lambda: list(_elements(((lambda _coconut_obj: _coconut_obj._value) if TYPE_CHECKING else _coconut.operator.attrgetter("_value")), root._value)))).__bind__)(  #195 (line in Coconut source)
        fromFoldable)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listTableIO)  #194 (line in Coconut source)


__all__ = [  #200 (line in Coconut source)
    "hashOf",  #201 (line in Coconut source)
    "find",  #202 (line in Coconut source)
    "put",  #203 (line in Coconut source)
    "remove",  #204 (line in Coconut source)
    "newTable",  #205 (line in Coconut source)
    "newTableIO",  #206 (line in Coconut source)
    "nullTable",  #207 (line in Coconut source)
    "allElements",  #208 (line in Coconut source)
    "sizeTable",  #209 (line in Coconut source)
    "lookupTable",  #210 (line in Coconut source)
    "insertTable",  #211 (line in Coconut source)
    "deleteTable",  #212 (line in Coconut source)
    "resetTable",  #213 (line in Coconut source)
    "focusTable",  #214 (line in Coconut source)
    "unfoldTable",  #215 (line in Coconut source)
    "listTable",  #216 (line in Coconut source)
    "listTableIO"]  #217 (line in Coconut source)
