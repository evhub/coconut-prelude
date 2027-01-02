#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe05020ce

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/SBV/Set.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Set: symbolic sets. They can hold infinitely many things: a set is either some elements, or
everything but some elements (a ComplementSet).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import itertools as _itertools  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Data.SBV.Core.Data import asArray  #9 (line in Coconut source)
from prelude.Data.SBV.Core.Data import ComplementSet  #9 (line in Coconut source)
from prelude.Data.SBV.Core.Data import lifted  #9 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literal  #9 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literalOf  #9 (line in Coconut source)
from prelude.Data.SBV.Core.Data import make  #9 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBool  #9 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBV  #9 (line in Coconut source)
from prelude.Data.SBV.Core.Data import variable  #9 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBool  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import kindOfType  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KSet  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sNot  #13 (line in Coconut source)
from prelude.typevars import TypeForm  #14 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)

@_coconut_tco  #21 (line in Coconut source)
def empty(tp: TypeForm[_coconut_typevar_A_0]) -> SBV[frozenset[_coconut_typevar_A_0]]:  #17 (line in Coconut source)
    """
    empty :: HasKind a => SSet a
    -- the set with nothing in it, from the type of its elements
    """  #21 (line in Coconut source)
    return _coconut_tail_call_of(literalOf)(KSet(kindOfType(tp)), frozenset())  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty)  #17 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #25 (line in Coconut source)

@_coconut_tco  #29 (line in Coconut source)
def full(tp: TypeForm[_coconut_typevar_A_1]) -> SBV[frozenset[_coconut_typevar_A_1]]:  #25 (line in Coconut source)
    """
    full :: HasKind a => SSet a
    -- the set with everything in it
    """  #29 (line in Coconut source)
    return _coconut_tail_call_of(literalOf)(KSet(kindOfType(tp)), ComplementSet(frozenset()))  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(full)  #25 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #33 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def universal(tp: TypeForm[_coconut_typevar_A_2]) -> SBV[frozenset[_coconut_typevar_A_2]]:  #33 (line in Coconut source)
    """
    universal :: HasKind a => SSet a
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(full)(tp)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universal)  #33 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #40 (line in Coconut source)

@_coconut_tco  #43 (line in Coconut source)
def singleton(x: SBV[_coconut_typevar_A_3]) -> SBV[frozenset[_coconut_typevar_A_3]]:  #40 (line in Coconut source)
    """
    singleton :: (Ord a, SymVal a) => SBV a -> SSet a
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(insert)(x, T.cast(T.Any, empty(T.cast(T.Any, x.kind))))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #40 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def fromList(tp: TypeForm[_coconut_typevar_A_4], xs: _coconut.typing.Iterable[T.Any]) -> SBV[frozenset[_coconut_typevar_A_4]]:  #47 (line in Coconut source)
    """
    fromList :: (Ord a, SymVal a) => [a] -> SSet a
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(literalOf)(KSet(kindOfType(tp)), frozenset(xs))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #47 (line in Coconut source)


_names: T.Iterator[int] = _itertools.count(1)  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #58 (line in Coconut source)
def _each(func: _coconut.typing.Callable[..., SBool], *xs: SBV[frozenset[_coconut_typevar_A_5]]) -> SBV[frozenset[_coconut_typevar_A_5]]:  #57 (line in Coconut source)
    """The set of what's true by way of whether it's in some sets."""  #58 (line in Coconut source)
    _coconut_where_kind_0: T.Any = xs[0].kind  #63 (line in Coconut source)
    _coconut_where_key_0 = variable(_coconut_where_kind_0.element, f"in!{next(_names)}")  #64 (line in Coconut source)


    if any((x.op != "literal" for x in xs)):  #61 (line in Coconut source)
        return _coconut_tail_call_of(make)("lambda", _coconut_where_key_0, (func(*(member(_coconut_where_key_0, x) for x in xs)),), _coconut_where_kind_0)  #60 (line in Coconut source)
    return _coconut_tail_call_of(literalOf)(_coconut_where_kind_0, _each_known(func, xs))  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #57 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _each_known(func: _coconut.typing.Callable[..., SBool], xs: T.Tuple[SBV[T.Any], ...]) -> T.Any:  #67 (line in Coconut source)
    _coconut_where_at_0 = lambda *here: func(*map(literal, here)).info  #69 (line in Coconut source)
    _coconut_where_mentioned_0 = frozenset().union(*(  #70 (line in Coconut source)
        x.info.excluded if (isinstance)(x.info, ComplementSet) else x.info for x in xs))  #71 (line in Coconut source)
    # what's in none of them that are finite is in all of the others
    _coconut_where_outside_0 = _coconut_where_at_0(*((isinstance)(x.info, ComplementSet) for x in xs))  #74 (line in Coconut source)
    _coconut_where_holds_0 = lambda x, k: asArray(x.info)(k)  #75 (line in Coconut source)
    _coconut_where_found_0 = frozenset(  #76 (line in Coconut source)
        (k for k in _coconut_where_mentioned_0 if _coconut_where_at_0(*(_coconut_where_holds_0(x, k) for x in xs)) != _coconut_where_outside_0))  #77 (line in Coconut source)


    if _coconut_where_outside_0:  #68 (line in Coconut source)
        return _coconut_tail_call_of(ComplementSet)(_coconut_where_found_0)  #68 (line in Coconut source)
    return _coconut_where_found_0  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_known)  #67 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def complement(xs: SBV[frozenset[_coconut_typevar_A_6]]) -> SBV[frozenset[_coconut_typevar_A_6]]:  #81 (line in Coconut source)
    """
    complement :: (Ord a, SymVal a) => SSet a -> SSet a
    -- everything that isn't in a set
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(_each)(sNot, xs)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complement)  #81 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def insert(x: _coconut.typing.Union[SBV[_coconut_typevar_A_7], _coconut_typevar_A_7], xs: SBV[frozenset[_coconut_typevar_A_7]]) -> SBV[frozenset[_coconut_typevar_A_7]]:  #89 (line in Coconut source)
    """
    insert :: (Ord a, SymVal a) => SBV a -> SSet a -> SSet a
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(_stored)(x, True, xs)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #89 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def delete(x: _coconut.typing.Union[SBV[_coconut_typevar_A_8], _coconut_typevar_A_8], xs: SBV[frozenset[_coconut_typevar_A_8]]) -> SBV[frozenset[_coconut_typevar_A_8]]:  #96 (line in Coconut source)
    """
    delete :: (Ord a, SymVal a) => SBV a -> SSet a -> SSet a
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(_stored)(x, False, xs)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _stored(x: T.Any, inside: bool, xs: SBV[T.Any]) -> SBV[T.Any]:  #103 (line in Coconut source)
    return _coconut_tail_call_of(make)(  #103 (line in Coconut source)
        "store",  #104 (line in Coconut source)
        None,  #105 (line in Coconut source)
        (xs, lifted(T.cast(KSet, xs.kind).element, x), literalOf(KBool(), inside)),  #106 (line in Coconut source)
        xs.kind)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stored)  #103 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def member(x: _coconut.typing.Union[SBV[_coconut_typevar_A_9], _coconut_typevar_A_9], xs: SBV[frozenset[_coconut_typevar_A_9]]) -> SBool:  #111 (line in Coconut source)
    """
    member :: (Ord a, SymVal a) => SBV a -> SSet a -> SBool
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(make)("select", None, (xs, lifted(T.cast(KSet, xs.kind).element, x)), KBool())  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #111 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def notMember(x: _coconut.typing.Union[SBV[_coconut_typevar_A_10], _coconut_typevar_A_10], xs: SBV[frozenset[_coconut_typevar_A_10]]) -> SBool:  #118 (line in Coconut source)
    """
    notMember :: (Ord a, SymVal a) => SBV a -> SSet a -> SBool
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(sNot)(member(x, xs))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #118 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #125 (line in Coconut source)

def null(xs: SBV[frozenset[_coconut_typevar_A_11]]) -> SBool:  #125 (line in Coconut source)
    """
    null :: (Ord a, SymVal a) => SSet a -> SBool
    """  #128 (line in Coconut source)
    return xs == literalOf(xs.kind, frozenset())  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #125 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def isEmpty(xs: SBV[frozenset[_coconut_typevar_A_12]]) -> SBool:  #132 (line in Coconut source)
    """
    isEmpty :: (Ord a, SymVal a) => SSet a -> SBool
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(null)(xs)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #132 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #139 (line in Coconut source)

def isFull(xs: SBV[frozenset[_coconut_typevar_A_13]]) -> SBool:  #139 (line in Coconut source)
    """
    isFull :: (Ord a, SymVal a) => SSet a -> SBool
    """  #142 (line in Coconut source)
    return xs == literalOf(xs.kind, ComplementSet(frozenset()))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFull)  #139 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def isUniversal(xs: SBV[frozenset[_coconut_typevar_A_14]]) -> SBool:  #146 (line in Coconut source)
    """
    isUniversal :: (Ord a, SymVal a) => SSet a -> SBool
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(isFull)(xs)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isUniversal)  #146 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def isSubsetOf(xs: SBV[frozenset[_coconut_typevar_A_15]], ys: SBV[frozenset[_coconut_typevar_A_15]]) -> SBool:  #153 (line in Coconut source)
    """
    isSubsetOf :: (Ord a, SymVal a) => SSet a -> SSet a -> SBool
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(isFull)(_each(lambda x, y: ~x | y, xs, ys))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubsetOf)  #153 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #160 (line in Coconut source)

def isProperSubsetOf(xs: SBV[frozenset[_coconut_typevar_A_16]], ys: SBV[frozenset[_coconut_typevar_A_16]]) -> SBool:  #160 (line in Coconut source)
    """
    isProperSubsetOf :: (Ord a, SymVal a) => SSet a -> SSet a -> SBool
    """  #163 (line in Coconut source)
    return isSubsetOf(xs, ys) & (xs != ys)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubsetOf)  #160 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def disjoint(xs: SBV[frozenset[_coconut_typevar_A_17]], ys: SBV[frozenset[_coconut_typevar_A_17]]) -> SBool:  #167 (line in Coconut source)
    """
    disjoint :: (Ord a, SymVal a) => SSet a -> SSet a -> SBool
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(null)(intersection(xs, ys))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoint)  #167 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def union(xs: SBV[frozenset[_coconut_typevar_A_18]], ys: SBV[frozenset[_coconut_typevar_A_18]]) -> SBV[frozenset[_coconut_typevar_A_18]]:  #174 (line in Coconut source)
    """
    union :: (Ord a, SymVal a) => SSet a -> SSet a -> SSet a
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(_each)((_coconut.operator.or_), xs, ys)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #174 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #181 (line in Coconut source)

def unions(xss: _coconut.typing.Sequence[SBV[frozenset[_coconut_typevar_A_19]]]) -> SBV[frozenset[_coconut_typevar_A_19]]:  #181 (line in Coconut source)
    """
    unions :: (Ord a, SymVal a) => [SSet a] -> SSet a
    -- of at least one set
    """  #185 (line in Coconut source)
    return reduce(union, xss)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #181 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def intersection(xs: SBV[frozenset[_coconut_typevar_A_20]], ys: SBV[frozenset[_coconut_typevar_A_20]]) -> SBV[frozenset[_coconut_typevar_A_20]]:  #189 (line in Coconut source)
    """
    intersection :: (Ord a, SymVal a) => SSet a -> SSet a -> SSet a
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(_each)((_coconut.operator.and_), xs, ys)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #189 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #196 (line in Coconut source)

def intersections(xss: _coconut.typing.Sequence[SBV[frozenset[_coconut_typevar_A_21]]]) -> SBV[frozenset[_coconut_typevar_A_21]]:  #196 (line in Coconut source)
    """
    intersections :: (Ord a, SymVal a) => [SSet a] -> SSet a
    """  #199 (line in Coconut source)
    return reduce(intersection, xss)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersections)  #196 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #206 (line in Coconut source)
def difference(xs: SBV[frozenset[_coconut_typevar_A_22]], ys: SBV[frozenset[_coconut_typevar_A_22]]) -> SBV[frozenset[_coconut_typevar_A_22]]:  #203 (line in Coconut source)
    """
    difference :: (Ord a, SymVal a) => SSet a -> SSet a -> SSet a
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(_each)(lambda x, y: x & ~y, xs, ys)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #203 (line in Coconut source)


__all__ = [  #210 (line in Coconut source)
    "complement",  #211 (line in Coconut source)
    "delete",  #212 (line in Coconut source)
    "difference",  #213 (line in Coconut source)
    "disjoint",  #214 (line in Coconut source)
    "empty",  #215 (line in Coconut source)
    "fromList",  #216 (line in Coconut source)
    "full",  #217 (line in Coconut source)
    "insert",  #218 (line in Coconut source)
    "intersection",  #219 (line in Coconut source)
    "intersections",  #220 (line in Coconut source)
    "isEmpty",  #221 (line in Coconut source)
    "isFull",  #222 (line in Coconut source)
    "isProperSubsetOf",  #223 (line in Coconut source)
    "isSubsetOf",  #224 (line in Coconut source)
    "isUniversal",  #225 (line in Coconut source)
    "member",  #226 (line in Coconut source)
    "notMember",  #227 (line in Coconut source)
    "null",  #228 (line in Coconut source)
    "singleton",  #229 (line in Coconut source)
    "union",  #230 (line in Coconut source)
    "unions",  #231 (line in Coconut source)
    "universal"]  #232 (line in Coconut source)
