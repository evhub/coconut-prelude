#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9e79a684

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/StmContainers/Map.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
StmContainers.Map (the stm-containers package): mutable maps for STM.

A TVar that holds a Data.Map would do, but then any two transactions that
change it get in each other's way. This is a hash table that's spread over
many TVars instead, so transactions that wait for a key (with retry) aren't
run again until something near it in the table changes.

    @do
    async def transfer(accounts: Map[str, int], n: int) -> STM[Unit]:
        await focus(F.adjust((.-n)), "from", accounts)
        await focus(F.insertOrMerge((+), n), "to", accounts)
        return pure(())

This module is meant to be imported qualified, as are the ones that it's used
with: F is Focus, which says what to do with one element, and listT(accounts)
is a ListT.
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #24 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #24 (line in Coconut source)
from prelude.DeferredFolds.UnfoldlM import UnfoldlM  #25 (line in Coconut source)
from prelude.Focus import Focus  #26 (line in Coconut source)
from prelude.Focus import mappingInput  #26 (line in Coconut source)
from prelude.ListT import ListT  #27 (line in Coconut source)
from prelude.StmContainers.Internal import deleteTable  #28 (line in Coconut source)
from prelude.StmContainers.Internal import focusTable  #28 (line in Coconut source)
from prelude.StmContainers.Internal import insertTable  #28 (line in Coconut source)
from prelude.StmContainers.Internal import listTable  #28 (line in Coconut source)
from prelude.StmContainers.Internal import listTableIO  #28 (line in Coconut source)
from prelude.StmContainers.Internal import lookupTable  #28 (line in Coconut source)
from prelude.StmContainers.Internal import newTable  #28 (line in Coconut source)
from prelude.StmContainers.Internal import newTableIO  #28 (line in Coconut source)
from prelude.StmContainers.Internal import nullTable  #28 (line in Coconut source)
from prelude.StmContainers.Internal import resetTable  #28 (line in Coconut source)
from prelude.StmContainers.Internal import sizeTable  #28 (line in Coconut source)
from prelude.StmContainers.Internal import unfoldTable  #28 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #44 (line in Coconut source)
class Map(_coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #44 (line in Coconut source)
    """
    data Map key value
    """  #47 (line in Coconut source)
    __slots__ = ("_table",)  #48 (line in Coconut source)

    def __init__(self, table: TVar[T.Any]) -> None:  #50 (line in Coconut source)
        self._table = table  # NOQA (initialization)  #51 (line in Coconut source)


    def __repr__(self) -> str:  #53 (line in Coconut source)
        return "<Map>"  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)

_key = _coconut.operator.itemgetter((0))  #56 (line in Coconut source)
_value = _coconut.operator.itemgetter((1))  #57 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def new() -> STM[Map[T.Any, T.Any]]:  #60 (line in Coconut source)
    """
    new :: STM (Map key value)
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(newTable().__fmap__)(Map)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(new)  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def newIO() -> IO[Map[T.Any, T.Any]]:  #67 (line in Coconut source)
    """
    newIO :: IO (Map key value)
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(newTableIO().__fmap__)(Map)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newIO)  #67 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def null(m: Map[T.Any, T.Any]) -> STM[bool]:  #74 (line in Coconut source)
    """
    null :: Map key value -> STM Bool
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(nullTable)(m._table)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #74 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def size(m: Map[T.Any, T.Any]) -> STM[int]:  #81 (line in Coconut source)
    """
    size :: Map key value -> STM Int
    -- goes through all of it
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(sizeTable)(m._table)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #81 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def focus(f: Focus[_coconut_typevar_V_1, _coconut_typevar_A_0], key: _coconut_typevar_K_1, m: Map[_coconut_typevar_K_1, _coconut_typevar_V_1]) -> STM[_coconut_typevar_A_0]:  #89 (line in Coconut source)
    """
    focus :: Hashable key => Focus value STM result -> key -> Map key value -> STM result
    -- does something with the value of a key, looking it up once
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(focusTable)(_key, mappingInput(lambda value: (key, value), _value, f), key, m._table)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(focus)  #89 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def lookup(key: _coconut_typevar_K_2, m: Map[_coconut_typevar_K_2, _coconut_typevar_V_2]) -> STM[Maybe[_coconut_typevar_V_2]]:  #97 (line in Coconut source)
    """
    lookup :: Hashable key => key -> Map key value -> STM (Maybe value)
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(lookupTable(_key, key, m._table).__fmap__)(_coconut_partial(fmap, _value))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #97 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def insert(value: _coconut_typevar_V_3, key: _coconut_typevar_K_3, m: Map[_coconut_typevar_K_3, _coconut_typevar_V_3]) -> STM[Unit]:  #104 (line in Coconut source)
    """
    insert :: Hashable key => value -> key -> Map key value -> STM ()
    -- (the value is first)
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(insertTable)(_key, (key, value), m._table)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #104 (line in Coconut source)


_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def delete(key: _coconut_typevar_K_4, m: Map[_coconut_typevar_K_4, T.Any]) -> STM[Unit]:  #112 (line in Coconut source)
    """
    delete :: Hashable key => key -> Map key value -> STM ()
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(deleteTable)(_key, key, m._table)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def reset(m: Map[T.Any, T.Any]) -> STM[Unit]:  #119 (line in Coconut source)
    """
    reset :: Map key value -> STM ()
    -- removes everything
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(resetTable)(m._table)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reset)  #119 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def unfoldlM(m: Map[_coconut_typevar_K_5, _coconut_typevar_V_4]) -> UnfoldlM[STM, (_coconut.typing.Tuple[_coconut_typevar_K_5, _coconut_typevar_V_4])]:  #127 (line in Coconut source)
    """
    unfoldlM :: Map key value -> UnfoldlM STM (key, value)
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(unfoldTable)(m._table)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldlM)  #127 (line in Coconut source)


_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #134 (line in Coconut source)
_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def listT(m: Map[_coconut_typevar_K_6, _coconut_typevar_V_5]) -> ListT[STM, (_coconut.typing.Tuple[_coconut_typevar_K_6, _coconut_typevar_V_5])]:  #134 (line in Coconut source)
    """
    listT :: Map key value -> ListT STM (key, value)
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(listTable)(m._table)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listT)  #134 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #141 (line in Coconut source)
_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def listTNonAtomic(m: Map[_coconut_typevar_K_7, _coconut_typevar_V_6]) -> ListT[IO, (_coconut.typing.Tuple[_coconut_typevar_K_7, _coconut_typevar_V_6])]:  #141 (line in Coconut source)
    """
    listTNonAtomic :: Map key value -> ListT IO (key, value)
    -- what's in it, without a transaction
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(listTableIO)(m._table)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listTNonAtomic)  #141 (line in Coconut source)


__all__ = [  #149 (line in Coconut source)
    "Map",  #150 (line in Coconut source)
    "new",  #151 (line in Coconut source)
    "newIO",  #152 (line in Coconut source)
    "null",  #153 (line in Coconut source)
    "size",  #154 (line in Coconut source)
    "focus",  #155 (line in Coconut source)
    "lookup",  #156 (line in Coconut source)
    "insert",  #157 (line in Coconut source)
    "delete",  #158 (line in Coconut source)
    "reset",  #159 (line in Coconut source)
    "unfoldlM",  #160 (line in Coconut source)
    "listT",  #161 (line in Coconut source)
    "listTNonAtomic"]  #162 (line in Coconut source)
