#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x426f14e0

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/StmContainers/Set.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
StmContainers.Set (the stm-containers package): mutable sets for STM, which
are spread over many TVars like StmContainers.Map. This module is meant to be
imported qualified.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #11 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #11 (line in Coconut source)
from prelude.DeferredFolds.UnfoldlM import UnfoldlM  #12 (line in Coconut source)
from prelude.Focus import Focus  #13 (line in Coconut source)
from prelude.Focus import mappingInput  #13 (line in Coconut source)
from prelude.ListT import ListT  #14 (line in Coconut source)
from prelude.StmContainers.Internal import deleteTable  #15 (line in Coconut source)
from prelude.StmContainers.Internal import focusTable  #15 (line in Coconut source)
from prelude.StmContainers.Internal import insertTable  #15 (line in Coconut source)
from prelude.StmContainers.Internal import listTable  #15 (line in Coconut source)
from prelude.StmContainers.Internal import listTableIO  #15 (line in Coconut source)
from prelude.StmContainers.Internal import lookupTable  #15 (line in Coconut source)
from prelude.StmContainers.Internal import newTable  #15 (line in Coconut source)
from prelude.StmContainers.Internal import newTableIO  #15 (line in Coconut source)
from prelude.StmContainers.Internal import nullTable  #15 (line in Coconut source)
from prelude.StmContainers.Internal import resetTable  #15 (line in Coconut source)
from prelude.StmContainers.Internal import sizeTable  #15 (line in Coconut source)
from prelude.StmContainers.Internal import unfoldTable  #15 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
class Set(_coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
    """
    data Set item
    """  #34 (line in Coconut source)
    __slots__ = ("_table",)  #35 (line in Coconut source)

    def __init__(self, table: TVar[T.Any]) -> None:  #37 (line in Coconut source)
        self._table = table  # NOQA (initialization)  #38 (line in Coconut source)


    def __repr__(self) -> str:  #40 (line in Coconut source)
        return "<Set>"  #40 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #40 (line in Coconut source)

@_coconut_tco  #43 (line in Coconut source)
def new() -> STM[Set[T.Any]]:  #43 (line in Coconut source)
    """
    new :: STM (Set item)
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(newTable().__fmap__)(Set)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(new)  #43 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def newIO() -> IO[Set[T.Any]]:  #50 (line in Coconut source)
    """
    newIO :: IO (Set item)
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(newTableIO().__fmap__)(Set)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newIO)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def null(s: Set[T.Any]) -> STM[bool]:  #57 (line in Coconut source)
    """
    null :: Set item -> STM Bool
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(nullTable)(s._table)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def size(s: Set[T.Any]) -> STM[int]:  #64 (line in Coconut source)
    """
    size :: Set item -> STM Int
    -- goes through all of it
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(sizeTable)(s._table)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #64 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def focus(f: Focus[Unit, _coconut_typevar_B_0], x: _coconut_typevar_A_1, s: Set[_coconut_typevar_A_1]) -> STM[_coconut_typevar_B_0]:  #72 (line in Coconut source)
    """
    focus :: Hashable item => Focus () STM result -> item -> Set item -> STM result
    -- the focus is on (), since all there is to change is whether x is there
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(focusTable)(ident, mappingInput(const(x), const(()), f), x, s._table)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(focus)  #72 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def lookup(x: _coconut_typevar_A_2, s: Set[_coconut_typevar_A_2]) -> STM[bool]:  #80 (line in Coconut source)
    """
    lookup :: Hashable item => item -> Set item -> STM Bool
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(lookupTable(ident, x, s._table).__fmap__)(lambda found: (isinstance)(found, Just))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #80 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def insert(x: _coconut_typevar_A_3, s: Set[_coconut_typevar_A_3]) -> STM[Unit]:  #87 (line in Coconut source)
    """
    insert :: Hashable item => item -> Set item -> STM ()
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(insertTable)(ident, x, s._table)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #87 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def delete(x: _coconut_typevar_A_4, s: Set[_coconut_typevar_A_4]) -> STM[Unit]:  #94 (line in Coconut source)
    """
    delete :: Hashable item => item -> Set item -> STM ()
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(deleteTable)(ident, x, s._table)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def reset(s: Set[T.Any]) -> STM[Unit]:  #101 (line in Coconut source)
    """
    reset :: Set item -> STM ()
    -- removes everything
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(resetTable)(s._table)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reset)  #101 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def unfoldlM(s: Set[_coconut_typevar_A_5]) -> UnfoldlM[STM, _coconut_typevar_A_5]:  #109 (line in Coconut source)
    """
    unfoldlM :: Set item -> UnfoldlM STM item
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(unfoldTable)(s._table)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldlM)  #109 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def listT(s: Set[_coconut_typevar_A_6]) -> ListT[STM, _coconut_typevar_A_6]:  #116 (line in Coconut source)
    """
    listT :: Set item -> ListT STM item
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(listTable)(s._table)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listT)  #116 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def listTNonAtomic(s: Set[_coconut_typevar_A_7]) -> ListT[IO, _coconut_typevar_A_7]:  #123 (line in Coconut source)
    """
    listTNonAtomic :: Set item -> ListT IO item
    -- what's in it, without a transaction
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(listTableIO)(s._table)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listTNonAtomic)  #123 (line in Coconut source)


__all__ = [  #131 (line in Coconut source)
    "Set",  #132 (line in Coconut source)
    "new",  #133 (line in Coconut source)
    "newIO",  #134 (line in Coconut source)
    "null",  #135 (line in Coconut source)
    "size",  #136 (line in Coconut source)
    "focus",  #137 (line in Coconut source)
    "lookup",  #138 (line in Coconut source)
    "insert",  #139 (line in Coconut source)
    "delete",  #140 (line in Coconut source)
    "reset",  #141 (line in Coconut source)
    "unfoldlM",  #142 (line in Coconut source)
    "listT",  #143 (line in Coconut source)
    "listTNonAtomic"]  #144 (line in Coconut source)
