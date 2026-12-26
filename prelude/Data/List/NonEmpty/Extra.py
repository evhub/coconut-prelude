#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf7168e7d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/List/NonEmpty/Extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.List.NonEmpty.Extra (the extra package): more functions on NonEmpty lists,
along with everything in Data.List.NonEmpty.

(extra's |> operator is snoc here, since Coconut has its own |>, and xs |: x is
appendr(xs, singleton(x)), since custom operators can't have colons.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.types import compare  #11 (line in Coconut source)
from prelude.base.types import eq  #11 (line in Coconut source)
import prelude.Data.List as _List  #12 (line in Coconut source)
import prelude.Data.List.Extra as _ListExtra  #13 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.List.NonEmpty")  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.List.NonEmpty import *  # NOQA (re-exported)  #14 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #14 (line in Coconut source)
import prelude.Data.List.NonEmpty as _NonEmpty  #15 (line in Coconut source)


@_coconut_tco  #18 (line in Coconut source)
def snoc(ne: NonEmpty[T.Any], x: T.Any) -> NonEmpty[T.Any]:  #18 (line in Coconut source)
    """
    (|>) :: NonEmpty a -> a -> NonEmpty a
    """  #21 (line in Coconut source)
    return _coconut_tail_call_of(appendList)(ne, [x,])  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #18 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def appendl(ne: NonEmpty[T.Any], xs: _coconut.typing.Iterable[T.Any]) -> NonEmpty[T.Any]:  #25 (line in Coconut source)
    """
    appendl :: NonEmpty a -> [a] -> NonEmpty a
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(appendList)(ne, xs)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendl)  #25 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def appendr(xs: _coconut.typing.Iterable[T.Any], ne: NonEmpty[T.Any]) -> NonEmpty[T.Any]:  #32 (line in Coconut source)
    """
    appendr :: [a] -> NonEmpty a -> NonEmpty a
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of(prependList)(xs, ne)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendr)  #32 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def union(ne1: NonEmpty[T.Any], ne2: NonEmpty[T.Any]) -> NonEmpty[T.Any]:  #39 (line in Coconut source)
    """
    union :: Eq a => NonEmpty a -> NonEmpty a -> NonEmpty a
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(unionBy)((_coconut.operator.eq), ne1, ne2)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #39 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def unionBy(  #46 (line in Coconut source)
    same: _coconut.typing.Callable[[T.Any, T.Any], bool],  #47 (line in Coconut source)
    ne1: NonEmpty[T.Any],  #48 (line in Coconut source)
    ne2: NonEmpty[T.Any]  #49 (line in Coconut source)
    ) -> NonEmpty[T.Any]:  #50 (line in Coconut source)
    """
    unionBy :: (a -> a -> Bool) -> NonEmpty a -> NonEmpty a -> NonEmpty a
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_List.unionBy(same, toList(ne1), toList(ne2)))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionBy)  #46 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def nubOrd(ne: NonEmpty[T.Any]) -> NonEmpty[T.Any]:  #57 (line in Coconut source)
    """
    nubOrd :: Ord a => NonEmpty a -> NonEmpty a
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(nubOrdOn)(ident, ne)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrd)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def nubOrdOn(key: _coconut.typing.Callable[[T.Any], T.Any], ne: NonEmpty[T.Any]) -> NonEmpty[T.Any]:  #64 (line in Coconut source)
    """
    nubOrdOn :: Ord b => (a -> b) -> NonEmpty a -> NonEmpty a
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_ListExtra.nubOrdOn(key, toList(ne)))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrdOn)  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def nubOrdBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], ne: NonEmpty[T.Any]) -> NonEmpty[T.Any]:  #71 (line in Coconut source)
    """
    nubOrdBy :: (a -> a -> Ordering) -> NonEmpty a -> NonEmpty a
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(nubBy)(lambda x, y: cmp(x, y) == eq, ne)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOrdBy)  #71 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def maximum1(ne: NonEmpty[T.Any]) -> T.Any:  #78 (line in Coconut source)
    """
    maximum1 :: Ord a => NonEmpty a -> a
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(maximumBy1)(compare, ne)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum1)  #78 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def minimum1(ne: NonEmpty[T.Any]) -> T.Any:  #85 (line in Coconut source)
    """
    minimum1 :: Ord a => NonEmpty a -> a
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(minimumBy1)(compare, ne)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum1)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def maximumBy1(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], ne: NonEmpty[T.Any]) -> T.Any:  #92 (line in Coconut source)
    """
    maximumBy1 :: (a -> a -> Ordering) -> NonEmpty a -> a
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(_List.maximumBy)(cmp, toList(ne))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy1)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def minimumBy1(cmp: _coconut.typing.Callable[[T.Any, T.Any], T.Any], ne: NonEmpty[T.Any]) -> T.Any:  #99 (line in Coconut source)
    """
    minimumBy1 :: (a -> a -> Ordering) -> NonEmpty a -> a
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(_List.minimumBy)(cmp, toList(ne))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy1)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def maximumOn1(key: _coconut.typing.Callable[[T.Any], T.Any], ne: NonEmpty[T.Any]) -> T.Any:  #106 (line in Coconut source)
    """
    maximumOn1 :: Ord b => (a -> b) -> NonEmpty a -> a
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(max)(toList(ne), key=key)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumOn1)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def minimumOn1(key: _coconut.typing.Callable[[T.Any], T.Any], ne: NonEmpty[T.Any]) -> T.Any:  #113 (line in Coconut source)
    """
    minimumOn1 :: Ord b => (a -> b) -> NonEmpty a -> a
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(min)(toList(ne), key=key)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumOn1)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def foldl1_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], ne: NonEmpty[T.Any]) -> T.Any:  #120 (line in Coconut source)
    """
    foldl1' :: (a -> a -> a) -> NonEmpty a -> a
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(func, toList(ne))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1_)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def repeatedly(  #127 (line in Coconut source)
    func: _coconut.typing.Callable[[NonEmpty[T.Any]], (_coconut.typing.Tuple[T.Any, _coconut.typing.Iterable[T.Any]])],  #128 (line in Coconut source)
    ne: NonEmpty[T.Any]  #129 (line in Coconut source)
    ) -> NonEmpty[T.Any]:  #130 (line in Coconut source)
    """
    repeatedly :: (NonEmpty a -> (b, [a])) -> NonEmpty a -> NonEmpty b
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_ListExtra.repeatedlyNE(func, toList(ne)))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatedly)  #127 (line in Coconut source)


__all__ = [  #137 (line in Coconut source)
    "snoc",  #138 (line in Coconut source)
    "appendl",  #139 (line in Coconut source)
    "appendr",  #140 (line in Coconut source)
    "union",  #141 (line in Coconut source)
    "unionBy",  #142 (line in Coconut source)
    "nubOrd",  #143 (line in Coconut source)
    "nubOrdOn",  #144 (line in Coconut source)
    "nubOrdBy",  #145 (line in Coconut source)
    "maximum1",  #146 (line in Coconut source)
    "minimum1",  #147 (line in Coconut source)
    "maximumBy1",  #148 (line in Coconut source)
    "minimumBy1",  #149 (line in Coconut source)
    "maximumOn1",  #150 (line in Coconut source)
    "minimumOn1",  #151 (line in Coconut source)
    "foldl1_",  #152 (line in Coconut source)
    "repeatedly"]  #153 (line in Coconut source)
__all__.extend(_NonEmpty.__all__)  # NOQA (re-exported; pyright reads this form)  #155 (line in Coconut source)
