#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb625c72e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/List/Split.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.List.Split: splitting lists on delimiters (as in Haskell's split
package).

The convenience functions (splitOn, splitWhen, chunksOf, wordsBy, ...)
cover most uses. They're built from a small combinator language: a
Splitter says what a delimiter is (onSublist, oneOf, whenElt) and what to
do with delimiters and blank chunks (dropDelims, keepDelimsL, condense,
dropBlanks, ...), and split(splitter, xs) applies it. Strings split into
strings.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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

from prelude.base.classes import rebuild  #15 (line in Coconut source)


A = T.TypeVar("A")  #18 (line in Coconut source)


class Splitter(_coconut.NamedTuple("Splitter", [("matcher", '_coconut.typing.Callable[[_coconut.typing.Sequence[T.Any], int], _coconut.typing.Optional[int]]'), ("delim_policy", 'str'), ("condensing", 'bool'), ("init_blank", 'bool'), ("final_blank", 'bool'), ("inner_blanks", 'bool')])):  #21 (line in Coconut source)
    """
    data Splitter a
    -- how to split: matcher(xs, i) is the length of the delimiter at
    --  position i of xs (or None); delim_policy is "keep", "drop", "left",
    --  or "right"; the booleans say whether to condense runs of
    --  delimiters and whether to keep initial, final, and inner blanks
    """  #35 (line in Coconut source)


    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('matcher', 'delim_policy', 'condensing', 'init_blank', 'final_blank', 'inner_blanks')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        matcher: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any], int], _coconut.typing.Optional[int]]  #21 (line in Coconut source)
        delim_policy: str  #21 (line in Coconut source)
        condensing: bool  #21 (line in Coconut source)
        init_blank: bool  #21 (line in Coconut source)
        final_blank: bool  #21 (line in Coconut source)
        inner_blanks: bool  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matcher, delim_policy, condensing, init_blank, final_blank, inner_blanks,) = _coconut.data_field_getters(6)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matcher', 'delim_policy', 'condensing', 'init_blank', 'final_blank', 'inner_blanks'))  #21 (line in Coconut source)

def _splitter(matcher: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any], int], _coconut.typing.Optional[int]]) -> Splitter:  #38 (line in Coconut source)
    return Splitter(matcher, "keep", False, True, True, True)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_splitter)  #38 (line in Coconut source)


def _sublist_matcher(sub: _coconut.typing.Sequence[T.Any], xs: _coconut.typing.Sequence[T.Any], i: int) -> _coconut.typing.Optional[int]:  #42 (line in Coconut source)
    return len(sub) if tuple(xs[i:i + len(sub)]) == tuple(sub) else None  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sublist_matcher)  #42 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def onSublist(sub: _coconut.typing.Iterable[T.Any]) -> Splitter:  #46 (line in Coconut source)
    """
    onSublist :: Eq a => [a] -> Splitter a
    -- a delimiter is the whole sublist sub (which, if it's empty, is found
    --  just before every element)
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(_splitter)(_coconut_partial(_sublist_matcher, tuple(sub)))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onSublist)  #46 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def oneOf(elts: _coconut.typing.Iterable[T.Any]) -> Splitter:  #55 (line in Coconut source)
    """
    oneOf :: Eq a => [a] -> Splitter a
    -- a delimiter is any one of elts
    """  #59 (line in Coconut source)
    _coconut_where_delims_0 = tuple(elts)  #61 (line in Coconut source)


    return _coconut_tail_call_of(_splitter)(lambda xs, i: 1 if xs[i] in _coconut_where_delims_0 else None)  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #55 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def whenElt(pred: _coconut.typing.Callable[[T.Any], bool]) -> Splitter:  #64 (line in Coconut source)
    """
    whenElt :: (a -> Bool) -> Splitter a
    -- a delimiter is any element satisfying pred
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(_splitter)(lambda xs, i: 1 if pred(xs[i]) else None)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenElt)  #64 (line in Coconut source)


defaultSplitter: Splitter = whenElt(const(False))  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def dropDelims(s: Splitter) -> Splitter:  #75 (line in Coconut source)
    """
    dropDelims :: Splitter a -> Splitter a
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(delim_policy="drop")  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropDelims)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def keepDelimsL(s: Splitter) -> Splitter:  #82 (line in Coconut source)
    """
    keepDelimsL :: Splitter a -> Splitter a
    -- attaches each delimiter to the start of the chunk after it
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(delim_policy="left")  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keepDelimsL)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def keepDelimsR(s: Splitter) -> Splitter:  #90 (line in Coconut source)
    """
    keepDelimsR :: Splitter a -> Splitter a
    -- attaches each delimiter to the end of the chunk before it
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(delim_policy="right")  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keepDelimsR)  #90 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def condense(s: Splitter) -> Splitter:  #98 (line in Coconut source)
    """
    condense :: Splitter a -> Splitter a
    -- treats a run of consecutive delimiters as a single delimiter
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(condensing=True, inner_blanks=True)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(condense)  #98 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def dropInitBlank(s: Splitter) -> Splitter:  #106 (line in Coconut source)
    """
    dropInitBlank :: Splitter a -> Splitter a
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(init_blank=False)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropInitBlank)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def dropFinalBlank(s: Splitter) -> Splitter:  #113 (line in Coconut source)
    """
    dropFinalBlank :: Splitter a -> Splitter a
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(final_blank=False)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropFinalBlank)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def dropInnerBlanks(s: Splitter) -> Splitter:  #120 (line in Coconut source)
    """
    dropInnerBlanks :: Splitter a -> Splitter a
    -- drops the blank chunks between consecutive delimiters, which stay
    --  separate
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(condensing=False, inner_blanks=False)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropInnerBlanks)  #120 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def dropBlanks(s: Splitter) -> Splitter:  #129 (line in Coconut source)
    """
    dropBlanks :: Splitter a -> Splitter a
    -- drops every blank chunk, by condensing consecutive delimiters into one
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of((dropInitBlank))(  #134 (line in Coconut source)
        (dropFinalBlank)(  #137 (line in Coconut source)
        (condense)(s)))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropBlanks)  #129 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def startsWith(sub: _coconut.typing.Iterable[T.Any]) -> Splitter:  #142 (line in Coconut source)
    """
    startsWith :: Eq a => [a] -> Splitter a
    -- splits before each occurrence of sub, keeping it
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of((dropInitBlank))(  #147 (line in Coconut source)
        (keepDelimsL)(  #149 (line in Coconut source)
        onSublist(sub)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startsWith)  #142 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def endsWith(sub: _coconut.typing.Iterable[T.Any]) -> Splitter:  #154 (line in Coconut source)
    """
    endsWith :: Eq a => [a] -> Splitter a
    -- splits after each occurrence of sub, keeping it
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of((dropFinalBlank))(  #159 (line in Coconut source)
        (keepDelimsR)(  #161 (line in Coconut source)
        onSublist(sub)))  #160 (line in Coconut source)


# Splitting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endsWith)  #154 (line in Coconut source)


def _find(s: Splitter, xs: _coconut.typing.Sequence[T.Any], start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]:  #169 (line in Coconut source)
    """The (start, end) of the first delimiter at or after start, if any."""  #170 (line in Coconut source)
    return next((  #171 (line in Coconut source)
            (i, i + n)  #173 (line in Coconut source)
            for i in range(start, len(xs))  #174 (line in Coconut source)
            if (n := s.matcher(xs, i)) is not None),  #175 (line in Coconut source)
        None)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #169 (line in Coconut source)


def _delimiters(s: Splitter, xs: _coconut.typing.Sequence[T.Any]) -> T.List[(_coconut.typing.Tuple[int, int])]:  #181 (line in Coconut source)
    """The positions of the delimiters in xs, found left to right without overlapping."""  #182 (line in Coconut source)
    if TYPE_CHECKING:  # type: ignore  #183 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_find(s, xs, max(b, a + 1))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  # type: ignore  #183 (line in Coconut source)
    else:  # type: ignore  #183 (line in Coconut source)
        @_coconut_tco  # type: ignore  #183 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  # type: ignore  #183 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # type: ignore  #183 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #183 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  # type: ignore  #183 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  # type: ignore  #183 (line in Coconut source)
                a = _coconut_sentinel  # type: ignore  #183 (line in Coconut source)
                b = _coconut_sentinel  # type: ignore  #183 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  # type: ignore  #183 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  # type: ignore  #183 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  # type: ignore  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  # type: ignore  #183 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  # type: ignore  #183 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  # type: ignore  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  # type: ignore  #183 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_0[0]  # type: ignore  #183 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_0[1]  # type: ignore  #183 (line in Coconut source)
            if _coconut_match_kwargs:  # type: ignore  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  # type: ignore  #183 (line in Coconut source)
            a = _coconut_match_set_name_a  # type: ignore  #183 (line in Coconut source)
            b = _coconut_match_set_name_b  # type: ignore  #183 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  # type: ignore  #183 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #183 (line in Coconut source)
            return _coconut_tail_call_of(_find)(s, xs, max(b, a + 1))  # type: ignore  #183 (line in Coconut source)

    return ((list)((takewhile)(lambda span: span is not None, iterate((((lambda _coconut_lambda_arg_0: ([(_find(s, xs, max(b, a + 1))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _find(s, xs, 0)))))  # type: ignore  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delimiters)  #181 (line in Coconut source)


def _condensed(spans: T.List[(_coconut.typing.Tuple[int, int])]) -> T.List[(_coconut.typing.Tuple[int, int])]:  #190 (line in Coconut source)
    """Merge delimiters with nothing between them."""  #191 (line in Coconut source)
    return (list)(zip((  #192 (line in Coconut source)
            start  #194 (line in Coconut source)
            for (_, end), (start, _) in zip([(None, None),] + spans, spans)  #195 (line in Coconut source)
            if start != end), (  #196 (line in Coconut source)
            end  #199 (line in Coconut source)
            for (_, end), (start, _) in zip(spans, spans[1:] + [(None, None),])  #200 (line in Coconut source)
            if start != end)))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_condensed)  #190 (line in Coconut source)


def _chunks(s: Splitter, xs: _coconut.typing.Sequence[T.Any]) -> T.List[(_coconut.typing.Tuple[str, T.Any])]:  #206 (line in Coconut source)
    """The text and delimiter chunks of xs, alternating, starting and ending with text."""  #207 (line in Coconut source)
    spans = ((_condensed if s.condensing else ident))(_delimiters(s, xs))  #208 (line in Coconut source)
    starts = [0,] + [end for _, end in spans]  #209 (line in Coconut source)
    ends = [start for start, _ in spans] + [len(xs),]  #210 (line in Coconut source)
    texts = [("text", xs[a:b]) for a, b in zip(starts, ends)]  #211 (line in Coconut source)
    delims = [("delim", xs[a:b]) for a, b in spans]  #212 (line in Coconut source)
    return [texts[0],] + [chunk for pair in zip(delims, texts[1:]) for chunk in pair]  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunks)  #206 (line in Coconut source)


if TYPE_CHECKING:  #216 (line in Coconut source)
    def _apply_delim_policy(policy: str, chunks: T.List[(_coconut.typing.Tuple[str, T.Any])]) -> T.List[(_coconut.typing.Tuple[str, T.Any])]:  #216 (line in Coconut source)
        """Drop the delimiters, or merge them into the chunks on their left or right (chunks alternate text, delim, ..., text)."""  #216 (line in Coconut source)

        if policy == "drop":  #219 (line in Coconut source)
            return chunks[::2]  #219 (line in Coconut source)
        if policy == "left":  #220 (line in Coconut source)
            return [chunks[0],] + [  #220 (line in Coconut source)
                ("text", d[1] + t[1]) for d, t in zip(chunks[1::2], chunks[2::2])]  #221 (line in Coconut source)
        if policy == "right":  #223 (line in Coconut source)
            return ([("text", t[1] + d[1]) for t, d in zip(chunks[::2], chunks[1::2])] + [chunks[-1],])  #224 (line in Coconut source)
        return chunks  #226 (line in Coconut source)


else:  #216 (line in Coconut source)
    @_coconut_match_params('1 policy, chunks', {"policy": 'str', "chunks": 'T.List[(_coconut.typing.Tuple[str, T.Any])]', "return": 'T.List[(_coconut.typing.Tuple[str, T.Any])]'})  #216 (line in Coconut source)
    def _apply_delim_policy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)
        """Drop the delimiters, or merge them into the chunks on their left or right (chunks alternate text, delim, ..., text)."""  #216 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #216 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #216 (line in Coconut source)
        if not _coconut_match_check_0:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chunks" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                if _coconut_match_args[0] == "drop":  #219 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunks")  #219 (line in Coconut source)
                    _coconut_match_set_name_chunks = _coconut_match_temp_1  #219 (line in Coconut source)
                    if not _coconut_match_kwargs:  #219 (line in Coconut source)
                        _coconut_match_check_0 = True  #219 (line in Coconut source)
            if _coconut_match_check_0:  #219 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #219 (line in Coconut source)

                return chunks[::2]  #219 (line in Coconut source)

        if not _coconut_match_check_0:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chunks" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                if _coconut_match_args[0] == "left":  #220 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunks")  #220 (line in Coconut source)
                    _coconut_match_set_name_chunks = _coconut_match_temp_2  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_0 = True  #220 (line in Coconut source)
            if _coconut_match_check_0:  #220 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #220 (line in Coconut source)

                return [chunks[0],] + [  #220 (line in Coconut source)
                    ("text", d[1] + t[1]) for d, t in zip(chunks[1::2], chunks[2::2])]  #221 (line in Coconut source)

        if not _coconut_match_check_0:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chunks" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                if _coconut_match_args[0] == "right":  #223 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunks")  #223 (line in Coconut source)
                    _coconut_match_set_name_chunks = _coconut_match_temp_3  #223 (line in Coconut source)
                    if not _coconut_match_kwargs:  #223 (line in Coconut source)
                        _coconut_match_check_0 = True  #223 (line in Coconut source)
            if _coconut_match_check_0:  #223 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #223 (line in Coconut source)

                return ([("text", t[1] + d[1]) for t, d in zip(chunks[::2], chunks[1::2])] + [chunks[-1],])  #224 (line in Coconut source)

        if not _coconut_match_check_0:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chunks" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunks")  #226 (line in Coconut source)
                _coconut_match_set_name_chunks = _coconut_match_temp_4  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_0 = True  #226 (line in Coconut source)
            if _coconut_match_check_0:  #226 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #226 (line in Coconut source)

                return chunks  #226 (line in Coconut source)



        if _coconut_match_check_0 is False:  #216 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apply_delim_policy', _coconut_match_args, _coconut_match_kwargs)  #216 (line in Coconut source)




def _apply_blank_policy(  #229 (line in Coconut source)
    s: Splitter,  #230 (line in Coconut source)
    chunks: T.List[(_coconut.typing.Tuple[str, T.Any])]  #231 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[str, T.Any])]:  #232 (line in Coconut source)
    return [  #233 (line in Coconut source)
        chunk  #234 (line in Coconut source)
        for i, chunk in enumerate(chunks)  #235 (line in Coconut source)
        if chunk[0] == "delim" or len(chunk[1]) or (  #236 (line in Coconut source)
            (s.init_blank or i > 0)  #237 (line in Coconut source)
            and (s.final_blank or i < len(chunks) - 1)  #238 (line in Coconut source)
            and (s.inner_blanks or i in (0, len(chunks) - 1)))]  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_blank_policy)  #229 (line in Coconut source)


def split(s: Splitter, xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #244 (line in Coconut source)
    """
    split :: Splitter a -> [a] -> [[a]]
    """  #247 (line in Coconut source)
    _coconut_where_items_0 = xs if (isinstance)(xs, (str, tuple, list)) else list(xs)  #259 (line in Coconut source)


    # Convenience functions:


    return (  #248 (line in Coconut source)
        (list)(  #257 (line in Coconut source)
        (map)(  #252 (line in Coconut source)
            lambda chunk: rebuild(xs, chunk[1]) if (isinstance)(xs, (str, tuple)) else list(  #253 (line in Coconut source)
                chunk[1]),  #254 (line in Coconut source)
        (_apply_blank_policy)(s,  #251 (line in Coconut source)
        (_apply_delim_policy)(s.delim_policy,  #250 (line in Coconut source)
        _chunks(s, _coconut_where_items_0))))))  #249 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #244 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def splitOn(delim: _coconut.typing.Sequence[A], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #265 (line in Coconut source)
    """
    splitOn :: Eq a => [a] -> [a] -> [[a]]
    -- splitOn(",", "a,b,,c") == ["a", "b", "", "c"]
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(split)(dropDelims(onSublist(delim)), xs)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOn)  #265 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def splitOneOf(delims: _coconut.typing.Iterable[A], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #273 (line in Coconut source)
    """
    splitOneOf :: Eq a => [a] -> [a] -> [[a]]
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(split)(dropDelims(oneOf(delims)), xs)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOneOf)  #273 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def splitWhen(pred: _coconut.typing.Callable[[A], bool], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #280 (line in Coconut source)
    """
    splitWhen :: (a -> Bool) -> [a] -> [[a]]
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(split)(dropDelims(whenElt(pred)), xs)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitWhen)  #280 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def endBy(delim: _coconut.typing.Sequence[A], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #287 (line in Coconut source)
    """
    endBy :: Eq a => [a] -> [a] -> [[a]]
    -- endBy(";", "a;b;") == ["a", "b"]
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(split)((dropFinalBlank)((dropDelims)(onSublist(delim))), xs)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #287 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def endByOneOf(delims: _coconut.typing.Iterable[A], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #295 (line in Coconut source)
    """
    endByOneOf :: Eq a => [a] -> [a] -> [[a]]
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(split)((dropFinalBlank)((dropDelims)(oneOf(delims))), xs)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endByOneOf)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def wordsBy(pred: _coconut.typing.Callable[[A], bool], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #302 (line in Coconut source)
    """
    wordsBy :: (a -> Bool) -> [a] -> [[a]]
    -- like words, splitting on elements satisfying pred
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(split)((dropBlanks)((dropDelims)(whenElt(pred))), xs)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wordsBy)  #302 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def linesBy(pred: _coconut.typing.Callable[[A], bool], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #310 (line in Coconut source)
    """
    linesBy :: (a -> Bool) -> [a] -> [[a]]
    -- like lines, splitting on elements satisfying pred
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(split)((dropFinalBlank)((dropDelims)(whenElt(pred))), xs)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linesBy)  #310 (line in Coconut source)


def chunksOf(n: int, xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #318 (line in Coconut source)
    """
    chunksOf :: Int -> [e] -> [[e]]
    """  #321 (line in Coconut source)
    _coconut_where_items_1 = xs if (isinstance)(xs, (str, tuple, list)) else list(xs)  #323 (line in Coconut source)


    return [_coconut_where_items_1[i:i + n] for i in range(0, len(_coconut_where_items_1), n)]  #322 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #318 (line in Coconut source)


def splitPlaces(ns: _coconut.typing.Iterable[int], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #326 (line in Coconut source)
    """
    splitPlaces :: Integral a => [a] -> [e] -> [[e]]
    -- chunks of the given lengths, stopping when xs runs out
    """  #330 (line in Coconut source)
    _coconut_where_items_2 = xs if (isinstance)(xs, (str, tuple, list)) else list(xs)  #332 (line in Coconut source)
    _coconut_where_starts_0 = (list)(scan((_coconut.operator.add), ns, 0))  #333 (line in Coconut source)


    return [_coconut_where_items_2[a:b] for a, b in zip(_coconut_where_starts_0, _coconut_where_starts_0[1:]) if a < len(_coconut_where_items_2)]  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitPlaces)  #326 (line in Coconut source)


def splitPlacesBlanks(ns: _coconut.typing.Iterable[int], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #336 (line in Coconut source)
    """
    splitPlacesBlanks :: Integral a => [a] -> [e] -> [[e]]
    -- like splitPlaces, but continues with blank chunks after xs runs out
    """  #340 (line in Coconut source)
    _coconut_where_items_3 = xs if (isinstance)(xs, (str, tuple, list)) else list(xs)  #342 (line in Coconut source)
    _coconut_where_starts_1 = (list)(scan((_coconut.operator.add), ns, 0))  #343 (line in Coconut source)


    return [_coconut_where_items_3[a:b] for a, b in zip(_coconut_where_starts_1, _coconut_where_starts_1[1:])]  #341 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitPlacesBlanks)  #336 (line in Coconut source)


def divvy(n: int, step: int, xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #346 (line in Coconut source)
    """
    divvy :: Int -> Int -> [a] -> [[a]]
    -- windows of length n, starting every step elements, dropping any
    --  incomplete window at the end
    """  #351 (line in Coconut source)
    _coconut_where_items_4 = xs if (isinstance)(xs, (str, tuple, list)) else list(xs)  #353 (line in Coconut source)


    return [_coconut_where_items_4[i:i + n] for i in range(0, len(_coconut_where_items_4) - n + 1, step)]  #352 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(divvy)  #346 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def mapSplitter(func: _coconut.typing.Callable[[T.Any], T.Any], s: Splitter) -> Splitter:  #356 (line in Coconut source)
    """
    mapSplitter :: (b -> a) -> Splitter a -> Splitter b
    -- a splitter that looks for its delimiters in func of each element
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(matcher=lambda xs, i: s.matcher(T.cast(T.Any, map(func, xs)), i))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSplitter)  #356 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def startsWithOneOf(elts: _coconut.typing.Iterable[T.Any]) -> Splitter:  #364 (line in Coconut source)
    """
    startsWithOneOf :: Eq a => [a] -> Splitter a
    -- splits before each of elts, keeping it
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of((dropInitBlank))(  #369 (line in Coconut source)
        (keepDelimsL)(  #371 (line in Coconut source)
        oneOf(elts)))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startsWithOneOf)  #364 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def endsWithOneOf(elts: _coconut.typing.Iterable[T.Any]) -> Splitter:  #376 (line in Coconut source)
    """
    endsWithOneOf :: Eq a => [a] -> Splitter a
    -- splits after each of elts, keeping it
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of((dropFinalBlank))(  #381 (line in Coconut source)
        (keepDelimsR)(  #383 (line in Coconut source)
        oneOf(elts)))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endsWithOneOf)  #376 (line in Coconut source)


def chop(func: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]])], xs: _coconut.typing.Sequence[T.Any]) -> T.List[T.Any]:  #388 (line in Coconut source)
    """
    chop :: ([a] -> (b, [a])) -> [a] -> [b]
    -- func takes a piece off the front of xs, over and over
    """  #392 (line in Coconut source)
    return (list)(unfold(lambda rest: func(rest) if rest else None, xs))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chop)  #388 (line in Coconut source)


__all__ = [  #396 (line in Coconut source)
    "Splitter",  #397 (line in Coconut source)
    "onSublist",  #398 (line in Coconut source)
    "oneOf",  #399 (line in Coconut source)
    "whenElt",  #400 (line in Coconut source)
    "defaultSplitter",  #401 (line in Coconut source)
    "dropDelims",  #402 (line in Coconut source)
    "keepDelimsL",  #403 (line in Coconut source)
    "keepDelimsR",  #404 (line in Coconut source)
    "condense",  #405 (line in Coconut source)
    "dropInitBlank",  #406 (line in Coconut source)
    "dropFinalBlank",  #407 (line in Coconut source)
    "dropInnerBlanks",  #408 (line in Coconut source)
    "dropBlanks",  #409 (line in Coconut source)
    "startsWith",  #410 (line in Coconut source)
    "endsWith",  #411 (line in Coconut source)
    "split",  #412 (line in Coconut source)
    "splitOn",  #413 (line in Coconut source)
    "splitOneOf",  #414 (line in Coconut source)
    "splitWhen",  #415 (line in Coconut source)
    "endBy",  #416 (line in Coconut source)
    "endByOneOf",  #417 (line in Coconut source)
    "wordsBy",  #418 (line in Coconut source)
    "linesBy",  #419 (line in Coconut source)
    "chunksOf",  #420 (line in Coconut source)
    "splitPlaces",  #421 (line in Coconut source)
    "splitPlacesBlanks",  #422 (line in Coconut source)
    "divvy",  #423 (line in Coconut source)
    "mapSplitter",  #424 (line in Coconut source)
    "startsWithOneOf",  #425 (line in Coconut source)
    "endsWithOneOf",  #426 (line in Coconut source)
    "chop"]  #427 (line in Coconut source)
