#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4f1bc5a4

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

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


class _Leaf(_coconut.NamedTuple("_Leaf", [("hashed", 'int'), ("elements", 'T.Tuple[T.Any, ...]')])):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('hashed', 'elements')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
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
class _Branch(_coconut.NamedTuple("_Branch", [("children", 'T.Mapping[int, TVar[T.Any]]')])):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('children',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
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
def _find(  #39 (line in Coconut source)
    root: TVar[T.Any],  #40 (line in Coconut source)
    hashed: int,  #41 (line in Coconut source)
    log: T.Any,  #42 (line in Coconut source)
    depth: int=0) -> (  #43 (line in Coconut source)
    _coconut.typing.Tuple[TVar[T.Any], T.Any, int]):  #44 (line in Coconut source)
    """The node that something with a hash would be at, or the branch that has none for it, and how deep that is."""  #45 (line in Coconut source)
    while True:  #39 (line in Coconut source)
        node = _read(root, log)  #46 (line in Coconut source)
        _coconut_case_match_to_0 = node  #47 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
        if TYPE_CHECKING:  #48 (line in Coconut source)
            _coconut_match_set_name_children = _coconut.unmatched  #48 (line in Coconut source)
            children = _coconut.unmatched  #48 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Branch):  #48 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Branch and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Branch, '_Branch', 1)  #48 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #48 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_0[0]  #48 (line in Coconut source)
                _coconut_case_match_check_0 = True  #48 (line in Coconut source)
        if _coconut_case_match_check_0:  #48 (line in Coconut source)
            children = _coconut_match_set_name_children  #48 (line in Coconut source)
        if _coconut_case_match_check_0 and not (_child(hashed, depth) in children):  #48 (line in Coconut source)
            _coconut_case_match_check_0 = False  #48 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                assert _child(hashed, depth) in children  #48 (line in Coconut source)
            try:  #49 (line in Coconut source)
                _coconut_tre_check_0 = _find is _coconut_recursive_func_0  #49 (line in Coconut source)
            except _coconut.NameError:  #49 (line in Coconut source)
                _coconut_tre_check_0 = False  #49 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #49 (line in Coconut source)
                (root, hashed, log, depth,) = (children[_child(hashed, depth)], hashed, log, depth + 1,)  #49 (line in Coconut source)
                continue  #49 (line in Coconut source)
            else:  #49 (line in Coconut source)
                return _coconut_tail_call_of(_find)(children[_child(hashed, depth)], hashed, log, depth + 1)  #49 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #50 (line in Coconut source)
            return (root, node, depth)  #51 (line in Coconut source)
        return None  #39 (line in Coconut source)

_coconut_recursive_func_0 = _find  #39 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #39 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    def _elements_at(node: T.Any, hashed: int) -> T.Tuple[T.Any, ...]:  #54 (line in Coconut source)

        _coconut_case_item_0 = node  #56 (line in Coconut source)
        if _coconut.bool():  #56 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Leaf)  #56 (line in Coconut source)
            at = _coconut_case_item_0.hashed  #56 (line in Coconut source)
            elements = _coconut_case_item_0.elements  #56 (line in Coconut source)
            if at == hashed:  #56 (line in Coconut source)
                return elements  #56 (line in Coconut source)
        return ()  #57 (line in Coconut source)


else:  #54 (line in Coconut source)
    @_coconut_match_params('1 node, hashed', {"node": 'T.Any', "hashed": 'int', "return": 'T.Tuple[T.Any, ...]'})  #54 (line in Coconut source)
    def _elements_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #54 (line in Coconut source)
        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("hashed" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #56 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("hashed")  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, _Leaf):  #56 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is _Leaf and _coconut.len(_coconut_match_temp_1) == 2 else _coconut_match_data_fields(_coconut_match_temp_1, _Leaf, '_Leaf', 2)  #56 (line in Coconut source)
                    _coconut_match_set_name_hashed = _coconut_match_temp_2  #56 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #56 (line in Coconut source)
                        _coconut_match_set_name_at = _coconut_match_temp_3[0]  #56 (line in Coconut source)
                        _coconut_match_set_name_elements = _coconut_match_temp_3[1]  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                at = _coconut_match_set_name_at  #56 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #56 (line in Coconut source)
                hashed = _coconut_match_set_name_hashed  #56 (line in Coconut source)
                if at == hashed:  #56 (line in Coconut source)

                    return elements  #56 (line in Coconut source)
                else:  #56 (line in Coconut source)
                    _coconut_match_check_0 = False  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 2:  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)

                return ()  #57 (line in Coconut source)



        if _coconut_match_check_0 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _elements_at', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




@_coconut_tco  #60 (line in Coconut source)
def find(  #60 (line in Coconut source)
    key_of: _coconut.typing.Callable[[T.Any], T.Any],  #61 (line in Coconut source)
    key: T.Any,  #62 (line in Coconut source)
    root: TVar[T.Any],  #63 (line in Coconut source)
    log: T.Any  #64 (line in Coconut source)
    ) -> Maybe[T.Any]:  #65 (line in Coconut source)
    """The element with a key."""  #66 (line in Coconut source)
    return _coconut_tail_call_of(_with_key)(key_of, key, _elements_at(_find(root, hashOf(key), log)[1], hashOf(key)))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #60 (line in Coconut source)


def _with_key(key_of: _coconut.typing.Callable[[T.Any], T.Any], key: T.Any, elements: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #70 (line in Coconut source)
    return next((Just(x) for x in elements if key_of(x) == key), nothing)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_key)  #70 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    def _with_leaf(node: T.Any, leaf: _Leaf, depth: int) -> T.Any:  #74 (line in Coconut source)
        """A node with a leaf added to it."""  #74 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #74 (line in Coconut source)
            if node is None or _coconut.isinstance(node, _Leaf) or _coconut.isinstance(node, _Branch):  #74 (line in Coconut source)
                pass  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                _coconut.match_must_be_total(node)  #74 (line in Coconut source)
        if node is None:  #77 (line in Coconut source)
            return leaf  #77 (line in Coconut source)
        _coconut_case_item_1 = node  #78 (line in Coconut source)
        if _coconut.bool():  #78 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Leaf)  #78 (line in Coconut source)
            _coconut_case_hashed_0 = _coconut_case_item_1.hashed  #78 (line in Coconut source)
            if _coconut_case_hashed_0 == leaf.hashed:  #78 (line in Coconut source)
                return leaf  #78 (line in Coconut source)
        _coconut_case_item_2 = node  #79 (line in Coconut source)
        if _coconut.bool():  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _Leaf)  #80 (line in Coconut source)
            _coconut_case_hashed_1 = _coconut_case_item_2.hashed  #80 (line in Coconut source)
            _coconut_case_elements_0 = _coconut_case_item_2.elements  #80 (line in Coconut source)
            if _child(_coconut_case_hashed_1, depth) == _child(leaf.hashed, depth):  #83 (line in Coconut source)
                return _Branch({  #85 (line in Coconut source)
                        _child(_coconut_case_hashed_1, depth): TVar(  #87 (line in Coconut source)
                            _with_leaf(_Leaf(_coconut_case_hashed_1, _coconut_case_elements_0), leaf, depth + 1))})  #88 (line in Coconut source)
        if _coconut.isinstance(node, _Leaf):  #92 (line in Coconut source)
            _coconut_case_hashed_2 = node.hashed  #92 (line in Coconut source)
            _coconut_case_elements_1 = node.elements  #92 (line in Coconut source)
            return _Branch({  #92 (line in Coconut source)
                _child(_coconut_case_hashed_2, depth): TVar(_Leaf(_coconut_case_hashed_2, _coconut_case_elements_1)),  #93 (line in Coconut source)
                _child(leaf.hashed, depth): TVar(leaf)})  #94 (line in Coconut source)
        if _coconut.isinstance(node, _Branch):  #96 (line in Coconut source)
            children = node.children  #96 (line in Coconut source)
            return _Branch(  #96 (line in Coconut source)
                {**children, _child(leaf.hashed, depth): TVar(leaf)})  #97 (line in Coconut source)


        raise _coconut.NotImplementedError  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    @_coconut_match_params('1 node, leaf, depth', {"node": 'T.Any', "leaf": '_Leaf', "depth": 'int', "return": 'T.Any'})  #74 (line in Coconut source)
    def _with_leaf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
        """A node with a leaf added to it."""  #74 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
        if not _coconut_match_check_1:  #77 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("leaf" not in _coconut_match_kwargs):  #77 (line in Coconut source)
                if _coconut_match_args[0] is None:  #77 (line in Coconut source)
                    _coconut_match_set_name_leaf = _coconut_match_args[1]  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #77 (line in Coconut source)

                return leaf  #77 (line in Coconut source)

        if not _coconut_match_check_1:  #78 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("leaf" not in _coconut_match_kwargs):  #78 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #78 (line in Coconut source)
                _coconut_match_set_name_leaf = _coconut_match_args[1]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Leaf):  #78 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Leaf and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, _Leaf, '_Leaf', 2)  #78 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #78 (line in Coconut source)
                        _coconut_match_set_name_hashed = _coconut_match_temp_5[0]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_1 = True  #78 (line in Coconut source)
            if _coconut_match_check_1:  #78 (line in Coconut source)
                hashed = _coconut_match_set_name_hashed  #78 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #78 (line in Coconut source)
                if hashed == leaf.hashed:  #78 (line in Coconut source)

                    return leaf  #78 (line in Coconut source)
                else:  #78 (line in Coconut source)
                    _coconut_match_check_1 = False  #78 (line in Coconut source)

        if not _coconut_match_check_1:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("leaf" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("depth" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #79 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaf")  #79 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("depth")  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Leaf):  #79 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Leaf and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, _Leaf, '_Leaf', 2)  #79 (line in Coconut source)
                    _coconut_match_set_name_leaf = _coconut_match_temp_7  #79 (line in Coconut source)
                    _coconut_match_set_name_depth = _coconut_match_temp_8  #79 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_hashed = _coconut_match_temp_9[0]  #79 (line in Coconut source)
                        _coconut_match_set_name_elements = _coconut_match_temp_9[1]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_1 = True  #79 (line in Coconut source)
            if _coconut_match_check_1:  #79 (line in Coconut source)
                hashed = _coconut_match_set_name_hashed  #79 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #79 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #79 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #79 (line in Coconut source)
                if _child(hashed, depth) == _child(leaf.hashed, depth):  #83 (line in Coconut source)

                    return _Branch({  #85 (line in Coconut source)
                            _child(hashed, depth): TVar(  #87 (line in Coconut source)
                                _with_leaf(_Leaf(hashed, elements), leaf, depth + 1))})  #88 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut_match_check_1 = False  #79 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("leaf" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("depth" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaf")  #92 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("depth")  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _Leaf):  #92 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Leaf and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, _Leaf, '_Leaf', 2)  #92 (line in Coconut source)
                    _coconut_match_set_name_leaf = _coconut_match_temp_11  #92 (line in Coconut source)
                    _coconut_match_set_name_depth = _coconut_match_temp_12  #92 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_hashed = _coconut_match_temp_13[0]  #92 (line in Coconut source)
                        _coconut_match_set_name_elements = _coconut_match_temp_13[1]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                hashed = _coconut_match_set_name_hashed  #92 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #92 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #92 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #92 (line in Coconut source)

                return _Branch({  #92 (line in Coconut source)
                    _child(hashed, depth): TVar(_Leaf(hashed, elements)),  #93 (line in Coconut source)
                    _child(leaf.hashed, depth): TVar(leaf)})  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("leaf" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("depth" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #96 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("leaf")  #96 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("depth")  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _Branch):  #96 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Branch and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, _Branch, '_Branch', 1)  #96 (line in Coconut source)
                    _coconut_match_set_name_leaf = _coconut_match_temp_15  #96 (line in Coconut source)
                    _coconut_match_set_name_depth = _coconut_match_temp_16  #96 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_17[0]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                children = _coconut_match_set_name_children  #96 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #96 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #96 (line in Coconut source)

                return _Branch(  #96 (line in Coconut source)
                    {**children, _child(leaf.hashed, depth): TVar(leaf)})  #97 (line in Coconut source)



        if _coconut_match_check_1 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_leaf', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




def put(key_of: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any, root: TVar[T.Any], log: T.Any) -> T.Any:  #101 (line in Coconut source)
    """The log after adding an element, in place of any that has its key."""  #102 (line in Coconut source)
    key = key_of(x)  #103 (line in Coconut source)
    hashed = hashOf(key)  #104 (line in Coconut source)
    tvar, node, depth = _find(root, hashed, log)  #105 (line in Coconut source)
    others = tuple((y for y in _elements_at(node, hashed) if key_of(y) != key))  #106 (line in Coconut source)
    return {**log, tvar: _with_leaf(node, _Leaf(hashed, (*others, x)), depth)}  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #101 (line in Coconut source)


def remove(key_of: _coconut.typing.Callable[[T.Any], T.Any], key: T.Any, root: TVar[T.Any], log: T.Any) -> T.Any:  #110 (line in Coconut source)
    """The log after removing the element with a key."""  #111 (line in Coconut source)
    tvar, node, _ = _find(root, hashOf(key), log)  #112 (line in Coconut source)
    elements = _elements_at(node, hashOf(key))  #113 (line in Coconut source)
    others = tuple((y for y in elements if key_of(y) != key))  #114 (line in Coconut source)
    return (  #115 (line in Coconut source)
        log  #116 (line in Coconut source)
        if len(others) == len(elements)  #117 (line in Coconut source)
        else {**log, tvar: _Leaf(hashOf(key), others) if others else None})  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(remove)  #110 (line in Coconut source)


if TYPE_CHECKING:  #122 (line in Coconut source)
    def _elements(read: _coconut.typing.Callable[[TVar[T.Any]], T.Any], node: T.Any) -> _coconut.typing.Iterable[T.Any]:  #122 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #122 (line in Coconut source)
            if node is None or _coconut.isinstance(node, _Leaf) or _coconut.isinstance(node, _Branch):  #122 (line in Coconut source)
                pass  #122 (line in Coconut source)
            else:  #122 (line in Coconut source)
                _coconut.match_must_be_total(node)  #122 (line in Coconut source)
        if node is None:  #124 (line in Coconut source)
            return ()  #124 (line in Coconut source)
        if _coconut.isinstance(node, _Leaf):  #125 (line in Coconut source)
            elements = node.elements  #125 (line in Coconut source)
            return elements  #125 (line in Coconut source)
        if _coconut.isinstance(node, _Branch):  #126 (line in Coconut source)
            children = node.children  #126 (line in Coconut source)
            return (x for i in sorted(children) for x in _elements(read, read(children[i])))  #127 (line in Coconut source)


        raise _coconut.NotImplementedError  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    @_coconut_match_params('2 read, node', {"read": '_coconut.typing.Callable[[TVar[T.Any]], T.Any]', "node": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #122 (line in Coconut source)
    def _elements(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        if not _coconut_match_check_2:  #124 (line in Coconut source)
            if _coconut_match_args_len == 2:  #124 (line in Coconut source)
                if _coconut_match_args[1] is None:  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_2 = True  #124 (line in Coconut source)
            if _coconut_match_check_2:  #124 (line in Coconut source)

                return ()  #124 (line in Coconut source)

        if not _coconut_match_check_2:  #125 (line in Coconut source)
            if _coconut_match_args_len == 2:  #125 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _Leaf):  #125 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Leaf and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, _Leaf, '_Leaf', 2)  #125 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_elements = _coconut_match_temp_19[1]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_2 = True  #125 (line in Coconut source)
            if _coconut_match_check_2:  #125 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #125 (line in Coconut source)

                return elements  #125 (line in Coconut source)

        if not _coconut_match_check_2:  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("read" not in _coconut_match_kwargs):  #126 (line in Coconut source)
                _coconut_match_set_name_read = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, _Branch):  #126 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is _Branch and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, _Branch, '_Branch', 1)  #126 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_21[0]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_2 = True  #126 (line in Coconut source)
            if _coconut_match_check_2:  #126 (line in Coconut source)
                read = _coconut_match_set_name_read  #126 (line in Coconut source)
                children = _coconut_match_set_name_children  #126 (line in Coconut source)

                return (x for i in sorted(children) for x in _elements(read, read(children[i])))  #127 (line in Coconut source)



        if _coconut_match_check_2 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _elements', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)




@_coconut_tco  #130 (line in Coconut source)
def newTable() -> STM[TVar[T.Any]]:  #130 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: (TVar(None), log))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTable)  #130 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def newTableIO() -> IO[TVar[T.Any]]:  #133 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: TVar(None))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTableIO)  #133 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def nullTable(root: TVar[T.Any]) -> STM[bool]:  #136 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: (not any((True for _ in _elements(_coconut_complex_partial(_read, {1: log}, 2, ()), _read(root, log)))), log))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullTable)  #136 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def allElements(root: TVar[T.Any]) -> STM[T.List[T.Any]]:  #140 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: (list(_elements(_coconut_complex_partial(_read, {1: log}, 2, ()), _read(root, log))), log))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allElements)  #140 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def sizeTable(root: TVar[T.Any]) -> STM[int]:  #144 (line in Coconut source)
    return _coconut_tail_call_of(allElements(root).__fmap__)(len)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizeTable)  #144 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def lookupTable(  #147 (line in Coconut source)
    key_of: _coconut.typing.Callable[[T.Any], T.Any],  #148 (line in Coconut source)
    key: T.Any,  #149 (line in Coconut source)
    root: TVar[T.Any]  #150 (line in Coconut source)
    ) -> STM[Maybe[T.Any]]:  #151 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: (find(key_of, key, root, log), log))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupTable)  #147 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def insertTable(key_of: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any, root: TVar[T.Any]) -> STM[T.Any]:  #155 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: ((), put(key_of, x, root, log)))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertTable)  #155 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def deleteTable(key_of: _coconut.typing.Callable[[T.Any], T.Any], key: T.Any, root: TVar[T.Any]) -> STM[T.Any]:  #159 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: ((), remove(key_of, key, root, log)))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteTable)  #159 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def resetTable(root: TVar[T.Any]) -> STM[T.Any]:  #163 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: ((), {**log, root: None}))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resetTable)  #163 (line in Coconut source)


if TYPE_CHECKING:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def _changeTable(key_of: _coconut.typing.Callable[[T.Any], T.Any], key: T.Any, root: TVar[T.Any], change: Change[T.Any]) -> STM[T.Any]:  #166 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #166 (line in Coconut source)
            if _coconut.isinstance(change, _coconut.unhandled_data_type(Leave, 0)[0] or Leave) or _coconut.isinstance(change, _coconut.unhandled_data_type(Remove, 0)[0] or Remove) or _coconut.isinstance(change, _coconut.unhandled_data_type(Set, 1)[0] or Set):  #166 (line in Coconut source)
                pass  #166 (line in Coconut source)
            else:  #166 (line in Coconut source)
                _coconut.match_must_be_total(change)  #166 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Leave, 'Leave', 0)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Remove, 'Remove', 0)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Set, 'Set', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Leave, _coconut.typing.cast(Leave, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #173 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_0):  #173 (line in Coconut source)
            return STM(lambda log: ((), log))  #173 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Remove, _coconut.typing.cast(Remove, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #174 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_1):  #174 (line in Coconut source)
            return deleteTable(key_of, key, root)  #174 (line in Coconut source)
        if _coconut.isinstance(change, Set):  #175 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Set)(change))[0]  #175 (line in Coconut source)
            return insertTable(key_of, x, root)  #175 (line in Coconut source)


        raise _coconut.NotImplementedError  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    @_coconut_match_params('4 key_of, key, root, change', {"key_of": '_coconut.typing.Callable[[T.Any], T.Any]', "key": 'T.Any', "root": 'TVar[T.Any]', "change": 'Change[T.Any]', "return": 'STM[T.Any]'})  #166 (line in Coconut source)
    def _changeTable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #166 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
        if not _coconut_match_check_3:  #173 (line in Coconut source)
            if _coconut_match_args_len == 4:  #173 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[3]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Leave if TYPE_CHECKING or _coconut_type(Leave) is _coconut_type else _coconut_checkable(Leave)):  #173 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Leave, 'Leave', 0)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_3 = True  #173 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #173 (line in Coconut source)
                        _coconut_match_check_3 = None  #173 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, Leave, 'Leave', 0, ())  #173 (line in Coconut source)
            if _coconut_match_check_3:  #173 (line in Coconut source)

                return _coconut_tail_call_of(STM)(lambda log: ((), log))  #173 (line in Coconut source)

        if not _coconut_match_check_3:  #174 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("key_of" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs) and ("root" not in _coconut_match_kwargs):  #174 (line in Coconut source)
                _coconut_match_set_name_key_of = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #174 (line in Coconut source)
                _coconut_match_set_name_root = _coconut_match_args[2]  #174 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[3]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Remove if TYPE_CHECKING or _coconut_type(Remove) is _coconut_type else _coconut_checkable(Remove)):  #174 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Remove, 'Remove', 0)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_3 = True  #174 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #174 (line in Coconut source)
                        _coconut_match_check_3 = None  #174 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_24, Remove, 'Remove', 0, ())  #174 (line in Coconut source)
            if _coconut_match_check_3:  #174 (line in Coconut source)
                key_of = _coconut_match_set_name_key_of  #174 (line in Coconut source)
                key = _coconut_match_set_name_key  #174 (line in Coconut source)
                root = _coconut_match_set_name_root  #174 (line in Coconut source)

                return _coconut_tail_call_of(deleteTable)(key_of, key, root)  #174 (line in Coconut source)

        if not _coconut_match_check_3:  #175 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("key_of" not in _coconut_match_kwargs) and ("root" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                _coconut_match_set_name_key_of = _coconut_match_args[0]  #175 (line in Coconut source)
                _coconut_match_set_name_root = _coconut_match_args[2]  #175 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Set if TYPE_CHECKING or _coconut_type(Set) is _coconut_type else _coconut_checkable(Set)):  #175 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Set, 'Set', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #175 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[0]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_3 = True  #175 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #175 (line in Coconut source)
                        _coconut_match_check_3 = None  #175 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_26, Set, 'Set', 1, ())  #175 (line in Coconut source)
            if _coconut_match_check_3:  #175 (line in Coconut source)
                key_of = _coconut_match_set_name_key_of  #175 (line in Coconut source)
                root = _coconut_match_set_name_root  #175 (line in Coconut source)
                x = _coconut_match_set_name_x  #175 (line in Coconut source)

                return _coconut_tail_call_of(insertTable)(key_of, x, root)  #175 (line in Coconut source)



        if not _coconut_match_check_3:  #166 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changeTable', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #166 (line in Coconut source)




@_coconut_tco  #178 (line in Coconut source)
def focusTable(  #178 (line in Coconut source)
    key_of: _coconut.typing.Callable[[T.Any], T.Any],  #179 (line in Coconut source)
    focus: Focus[T.Any, T.Any],  #180 (line in Coconut source)
    key: T.Any,  #181 (line in Coconut source)
    root: TVar[T.Any]  #182 (line in Coconut source)
    ) -> STM[T.Any]:  #183 (line in Coconut source)
    """Runs a focus on the element with a key, and makes the change that it results in."""  #184 (line in Coconut source)
    return _coconut_tail_call_of(lookupTable(key_of, key, root).__bind__(  #185 (line in Coconut source)
        lambda found: focus.present(found.x) if (isinstance)(found, Just) else focus.absent  #186 (line in Coconut source)
        ).__bind__)(lambda done: _changeTable(key_of, key, root, done[1]).__fmap__(const(done[0])))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(focusTable)  #178 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def unfoldTable(root: TVar[T.Any]) -> UnfoldlM[T.Any, T.Any]:  #190 (line in Coconut source)
    return _coconut_tail_call_of(UnfoldlM)(  #191 (line in Coconut source)
        lambda step, acc: allElements(root).__bind__(lambda xs: foldable(xs).run(step, acc)))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldTable)  #190 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def listTable(root: TVar[T.Any]) -> ListT[T.Any, T.Any]:  #196 (line in Coconut source)
    return _coconut_tail_call_of(ListT.__lift__(allElements(root)).__bind__)(fromFoldable)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listTable)  #196 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def listTableIO(root: TVar[T.Any]) -> ListT[T.Any, T.Any]:  #200 (line in Coconut source)
    return _coconut_tail_call_of(ListT.__lift__(IO(lambda: list(_elements(((lambda _coconut_obj: _coconut_obj._value) if TYPE_CHECKING else _coconut.operator.attrgetter("_value")), root._value)))).__bind__)(  #201 (line in Coconut source)
        fromFoldable)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listTableIO)  #200 (line in Coconut source)


__all__ = [  #206 (line in Coconut source)
    "hashOf",  #207 (line in Coconut source)
    "find",  #208 (line in Coconut source)
    "put",  #209 (line in Coconut source)
    "remove",  #210 (line in Coconut source)
    "newTable",  #211 (line in Coconut source)
    "newTableIO",  #212 (line in Coconut source)
    "nullTable",  #213 (line in Coconut source)
    "allElements",  #214 (line in Coconut source)
    "sizeTable",  #215 (line in Coconut source)
    "lookupTable",  #216 (line in Coconut source)
    "insertTable",  #217 (line in Coconut source)
    "deleteTable",  #218 (line in Coconut source)
    "resetTable",  #219 (line in Coconut source)
    "focusTable",  #220 (line in Coconut source)
    "unfoldTable",  #221 (line in Coconut source)
    "listTable",  #222 (line in Coconut source)
    "listTableIO"]  #223 (line in Coconut source)
