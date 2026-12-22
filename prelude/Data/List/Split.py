#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf60d124b

# Compiled with Coconut version 3.4.0-post_dev17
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.classes import rebuild  #15 (line in Coconut source)


A = T.TypeVar("A")  #18 (line in Coconut source)


class Splitter(_coconut.typing.NamedTuple("Splitter", [("matcher", '_coconut.typing.Callable[[_coconut.typing.Sequence[T.Any], int], _coconut.typing.Optional[int]]'), ("delim_policy", 'str'), ("condensing", 'bool'), ("init_blank", 'bool'), ("final_blank", 'bool'), ("inner_blanks", 'bool')])):  #21 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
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
    -- a delimiter is the whole sublist sub
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(_splitter)(_coconut_partial(_sublist_matcher, tuple(sub)))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onSublist)  #46 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def oneOf(elts: _coconut.typing.Iterable[T.Any]) -> Splitter:  #54 (line in Coconut source)
    """
    oneOf :: Eq a => [a] -> Splitter a
    -- a delimiter is any one of elts
    """  #58 (line in Coconut source)
    _coconut_where_delims_0 = tuple(elts)  #60 (line in Coconut source)


    return _coconut_tail_call_of(_splitter)(lambda xs, i: 1 if xs[i] in _coconut_where_delims_0 else None)  #59 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #54 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def whenElt(pred: _coconut.typing.Callable[[T.Any], bool]) -> Splitter:  #63 (line in Coconut source)
    """
    whenElt :: (a -> Bool) -> Splitter a
    -- a delimiter is any element satisfying pred
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(_splitter)(lambda xs, i: 1 if pred(xs[i]) else None)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenElt)  #63 (line in Coconut source)


defaultSplitter: Splitter = onSublist(())  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def dropDelims(s: Splitter) -> Splitter:  #74 (line in Coconut source)
    """
    dropDelims :: Splitter a -> Splitter a
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(delim_policy="drop")  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropDelims)  #74 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def keepDelimsL(s: Splitter) -> Splitter:  #81 (line in Coconut source)
    """
    keepDelimsL :: Splitter a -> Splitter a
    -- attaches each delimiter to the start of the chunk after it
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(delim_policy="left")  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keepDelimsL)  #81 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def keepDelimsR(s: Splitter) -> Splitter:  #89 (line in Coconut source)
    """
    keepDelimsR :: Splitter a -> Splitter a
    -- attaches each delimiter to the end of the chunk before it
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(delim_policy="right")  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keepDelimsR)  #89 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def condense(s: Splitter) -> Splitter:  #97 (line in Coconut source)
    """
    condense :: Splitter a -> Splitter a
    -- treats a run of consecutive delimiters as a single delimiter
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(condensing=True)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(condense)  #97 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def dropInitBlank(s: Splitter) -> Splitter:  #105 (line in Coconut source)
    """
    dropInitBlank :: Splitter a -> Splitter a
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(init_blank=False)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropInitBlank)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def dropFinalBlank(s: Splitter) -> Splitter:  #112 (line in Coconut source)
    """
    dropFinalBlank :: Splitter a -> Splitter a
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(final_blank=False)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropFinalBlank)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def dropInnerBlanks(s: Splitter) -> Splitter:  #119 (line in Coconut source)
    """
    dropInnerBlanks :: Splitter a -> Splitter a
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(inner_blanks=False)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropInnerBlanks)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def dropBlanks(s: Splitter) -> Splitter:  #126 (line in Coconut source)
    """
    dropBlanks :: Splitter a -> Splitter a
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of((dropInnerBlanks))(  #130 (line in Coconut source)
        (dropFinalBlank)(  #133 (line in Coconut source)
        (dropInitBlank)(s)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropBlanks)  #126 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def startsWith(sub: _coconut.typing.Iterable[T.Any]) -> Splitter:  #138 (line in Coconut source)
    """
    startsWith :: Eq a => [a] -> Splitter a
    -- splits before each occurrence of sub, keeping it
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of((dropInitBlank))(  #143 (line in Coconut source)
        (keepDelimsL)(  #145 (line in Coconut source)
        onSublist(sub)))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startsWith)  #138 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def endsWith(sub: _coconut.typing.Iterable[T.Any]) -> Splitter:  #150 (line in Coconut source)
    """
    endsWith :: Eq a => [a] -> Splitter a
    -- splits after each occurrence of sub, keeping it
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of((dropFinalBlank))(  #155 (line in Coconut source)
        (keepDelimsR)(  #157 (line in Coconut source)
        onSublist(sub)))  #156 (line in Coconut source)


# Splitting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endsWith)  #150 (line in Coconut source)


def _find(s: Splitter, xs: _coconut.typing.Sequence[T.Any], start: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]:  #165 (line in Coconut source)
    """The (start, end) of the first delimiter at or after start, if any."""  #166 (line in Coconut source)
    return next(((i, i + n) for i in range(start, len(xs)) if (n := s.matcher(xs, i))), None)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #165 (line in Coconut source)


def _delimiters(s: Splitter, xs: _coconut.typing.Sequence[T.Any]) -> T.List[(_coconut.typing.Tuple[int, int])]:  #170 (line in Coconut source)
    """The positions of the delimiters in xs, found left to right without overlapping."""  #171 (line in Coconut source)
    return ((list)((takewhile)(bool, iterate(lambda span: _find(s, xs, span[1]), _find(s, xs, 0)))))  # type: ignore  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delimiters)  #170 (line in Coconut source)


def _condensed(spans: T.List[(_coconut.typing.Tuple[int, int])]) -> T.List[(_coconut.typing.Tuple[int, int])]:  #179 (line in Coconut source)
    """Merge delimiters with nothing between them."""  #180 (line in Coconut source)
    return reduce(  #181 (line in Coconut source)
        lambda acc, span: acc[:-1] + [(acc[-1][0], span[1]),] if acc and acc[-1][1] == span[0] else acc + [span,],  #182 (line in Coconut source)
        spans, [])  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_condensed)  #179 (line in Coconut source)


def _chunks(s: Splitter, xs: _coconut.typing.Sequence[T.Any]) -> T.List[(_coconut.typing.Tuple[str, T.Any])]:  #188 (line in Coconut source)
    """The text and delimiter chunks of xs, alternating, starting and ending with text."""  #189 (line in Coconut source)
    spans = ((_condensed if s.condensing else ident))(_delimiters(s, xs))  #190 (line in Coconut source)
    starts = [0,] + [end for _, end in spans]  #191 (line in Coconut source)
    ends = [start for start, _ in spans] + [len(xs),]  #192 (line in Coconut source)
    texts = [("text", xs[a:b]) for a, b in zip(starts, ends)]  #193 (line in Coconut source)
    delims = [("delim", xs[a:b]) for a, b in spans]  #194 (line in Coconut source)
    return [texts[0],] + [chunk for pair in zip(delims, texts[1:]) for chunk in pair]  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunks)  #188 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    def _apply_delim_policy(policy: str, chunks: T.List[(_coconut.typing.Tuple[str, T.Any])]) -> T.List[(_coconut.typing.Tuple[str, T.Any])]:  #198 (line in Coconut source)
        """Drop the delimiters, or merge them into the chunks on their left or right (chunks alternate text, delim, ..., text)."""  #198 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #198 (line in Coconut source)
else:  #198 (line in Coconut source)
    @_coconut_match_params('1 policy, chunks', {"policy": 'str', "chunks": 'T.List[(_coconut.typing.Tuple[str, T.Any])]', "return": 'T.List[(_coconut.typing.Tuple[str, T.Any])]'})  #198 (line in Coconut source)
    def _apply_delim_policy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)
        """Drop the delimiters, or merge them into the chunks on their left or right (chunks alternate text, delim, ..., text)."""  #198 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #198 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #198 (line in Coconut source)
        if not _coconut_match_check_0:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_match_set_name_chunks = _coconut_sentinel  #201 (line in Coconut source)
                chunks = _coconut_sentinel  #201 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chunks" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                if _coconut_match_args[0] == "drop":  #201 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunks")  #201 (line in Coconut source)
                    _coconut_match_set_name_chunks = _coconut_match_temp_0  #201 (line in Coconut source)
                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                        _coconut_match_check_0 = True  #201 (line in Coconut source)
            if _coconut_match_check_0:  #201 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #201 (line in Coconut source)

                return chunks[::2]  #201 (line in Coconut source)

        if not _coconut_match_check_0:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #202 (line in Coconut source)
                _coconut_match_set_name_chunks = _coconut_sentinel  #202 (line in Coconut source)
                chunks = _coconut_sentinel  #202 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chunks" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                if _coconut_match_args[0] == "left":  #202 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunks")  #202 (line in Coconut source)
                    _coconut_match_set_name_chunks = _coconut_match_temp_1  #202 (line in Coconut source)
                    if not _coconut_match_kwargs:  #202 (line in Coconut source)
                        _coconut_match_check_0 = True  #202 (line in Coconut source)
            if _coconut_match_check_0:  #202 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #202 (line in Coconut source)

                return [chunks[0],] + [("text", d[1] + t[1]) for d, t in zip(chunks[1::2], chunks[2::2])]  #202 (line in Coconut source)

        if not _coconut_match_check_0:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #203 (line in Coconut source)
                _coconut_match_set_name_chunks = _coconut_sentinel  #203 (line in Coconut source)
                chunks = _coconut_sentinel  #203 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chunks" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                if _coconut_match_args[0] == "right":  #203 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunks")  #203 (line in Coconut source)
                    _coconut_match_set_name_chunks = _coconut_match_temp_2  #203 (line in Coconut source)
                    if not _coconut_match_kwargs:  #203 (line in Coconut source)
                        _coconut_match_check_0 = True  #203 (line in Coconut source)
            if _coconut_match_check_0:  #203 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #203 (line in Coconut source)

                return [("text", t[1] + d[1]) for t, d in zip(chunks[::2], chunks[1::2])] + [chunks[-1],]  #203 (line in Coconut source)

        if not _coconut_match_check_0:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #204 (line in Coconut source)
                _coconut_match_set_name_chunks = _coconut_sentinel  #204 (line in Coconut source)
                chunks = _coconut_sentinel  #204 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("chunks" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("chunks")  #204 (line in Coconut source)
                _coconut_match_set_name_chunks = _coconut_match_temp_3  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_0 = True  #204 (line in Coconut source)
            if _coconut_match_check_0:  #204 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #204 (line in Coconut source)

                return chunks  #204 (line in Coconut source)



        if _coconut_match_check_0 is False:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apply_delim_policy:', _coconut_match_args)  #198 (line in Coconut source)




def _apply_blank_policy(s: Splitter, chunks: T.List[(_coconut.typing.Tuple[str, T.Any])]) -> T.List[(_coconut.typing.Tuple[str, T.Any])]:  #207 (line in Coconut source)
    return [  #208 (line in Coconut source)
        chunk  #209 (line in Coconut source)
        for i, chunk in enumerate(chunks)  #210 (line in Coconut source)
        if chunk[0] == "delim" or len(chunk[1]) or (  #211 (line in Coconut source)
            s.init_blank if i == 0 else s.final_blank if i == len(chunks) - 1 else s.inner_blanks)]  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_blank_policy)  #207 (line in Coconut source)


def split(s: Splitter, xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #217 (line in Coconut source)
    """
    split :: Splitter a -> [a] -> [[a]]
    """  #220 (line in Coconut source)
    _coconut_where_items_0 = xs if (isinstance)(xs, (str, tuple, list)) else list(xs)  #228 (line in Coconut source)


    return (  #221 (line in Coconut source)
        (list)(  #226 (line in Coconut source)
        (map)(lambda chunk: rebuild(xs, chunk[1]) if (isinstance)(xs, (str, tuple)) else list(chunk[1]),  #225 (line in Coconut source)
        (_apply_blank_policy)(s,  #224 (line in Coconut source)
        (_apply_delim_policy)(s.delim_policy,  #223 (line in Coconut source)
        _chunks(s, _coconut_where_items_0))))))  #222 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #217 (line in Coconut source)


def _split_empty(xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #231 (line in Coconut source)
    return [xs[:0] if (isinstance)(xs, str) else [],] + [rebuild(xs, (x,)) if (isinstance)(xs, str) else [x,] for x in xs]  #232 (line in Coconut source)


# Convenience functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_empty)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def splitOn(delim: _coconut.typing.Sequence[A], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #238 (line in Coconut source)
    """
    splitOn :: Eq a => [a] -> [a] -> [[a]]
    -- splitOn(",", "a,b,,c") == ["a", "b", "", "c"]
    """  #242 (line in Coconut source)
    if len(delim):  #243 (line in Coconut source)
        return _coconut_tail_call_of(split)(dropDelims(onSublist(delim)), xs)  #243 (line in Coconut source)
    return _coconut_tail_call_of(_split_empty)(xs)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOn)  #238 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def splitOneOf(delims: _coconut.typing.Iterable[A], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #246 (line in Coconut source)
    """
    splitOneOf :: Eq a => [a] -> [a] -> [[a]]
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(split)(dropDelims(oneOf(delims)), xs)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOneOf)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def splitWhen(pred: _coconut.typing.Callable[[A], bool], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #253 (line in Coconut source)
    """
    splitWhen :: (a -> Bool) -> [a] -> [[a]]
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(split)(dropDelims(whenElt(pred)), xs)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitWhen)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def endBy(delim: _coconut.typing.Sequence[A], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #260 (line in Coconut source)
    """
    endBy :: Eq a => [a] -> [a] -> [[a]]
    -- endBy(";", "a;b;") == ["a", "b"]
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(split)((dropFinalBlank)((dropDelims)(onSublist(delim))), xs)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #260 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def endByOneOf(delims: _coconut.typing.Iterable[A], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #268 (line in Coconut source)
    """
    endByOneOf :: Eq a => [a] -> [a] -> [[a]]
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(split)((dropFinalBlank)((dropDelims)(oneOf(delims))), xs)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endByOneOf)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def wordsBy(pred: _coconut.typing.Callable[[A], bool], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #275 (line in Coconut source)
    """
    wordsBy :: (a -> Bool) -> [a] -> [[a]]
    -- like words, splitting on elements satisfying pred
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(split)((dropBlanks)((dropDelims)(whenElt(pred))), xs)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wordsBy)  #275 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def linesBy(pred: _coconut.typing.Callable[[A], bool], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #283 (line in Coconut source)
    """
    linesBy :: (a -> Bool) -> [a] -> [[a]]
    -- like lines, splitting on elements satisfying pred
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(split)((dropFinalBlank)((dropDelims)(whenElt(pred))), xs)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linesBy)  #283 (line in Coconut source)


def chunksOf(n: int, xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #291 (line in Coconut source)
    """
    chunksOf :: Int -> [e] -> [[e]]
    """  #294 (line in Coconut source)
    _coconut_where_items_1 = xs if (isinstance)(xs, (str, tuple, list)) else list(xs)  #296 (line in Coconut source)


    return [_coconut_where_items_1[i:i + n] for i in range(0, len(_coconut_where_items_1), n)]  #295 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #291 (line in Coconut source)


def splitPlaces(ns: _coconut.typing.Iterable[int], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #299 (line in Coconut source)
    """
    splitPlaces :: Integral a => [a] -> [e] -> [[e]]
    -- chunks of the given lengths, stopping when xs runs out
    """  #303 (line in Coconut source)
    _coconut_where_items_2 = xs if (isinstance)(xs, (str, tuple, list)) else list(xs)  #305 (line in Coconut source)
    _coconut_where_starts_0 = (list)(scan((_coconut.operator.add), ns, 0))  #306 (line in Coconut source)


    return [_coconut_where_items_2[a:b] for a, b in zip(_coconut_where_starts_0, _coconut_where_starts_0[1:]) if a < len(_coconut_where_items_2)]  #304 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitPlaces)  #299 (line in Coconut source)


def splitPlacesBlanks(ns: _coconut.typing.Iterable[int], xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #309 (line in Coconut source)
    """
    splitPlacesBlanks :: Integral a => [a] -> [e] -> [[e]]
    -- like splitPlaces, but continues with blank chunks after xs runs out
    """  #313 (line in Coconut source)
    _coconut_where_items_3 = xs if (isinstance)(xs, (str, tuple, list)) else list(xs)  #315 (line in Coconut source)
    _coconut_where_starts_1 = (list)(scan((_coconut.operator.add), ns, 0))  #316 (line in Coconut source)


    return [_coconut_where_items_3[a:b] for a, b in zip(_coconut_where_starts_1, _coconut_where_starts_1[1:])]  #314 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitPlacesBlanks)  #309 (line in Coconut source)


def divvy(n: int, step: int, xs: _coconut.typing.Iterable[A]) -> T.List[T.Any]:  #319 (line in Coconut source)
    """
    divvy :: Int -> Int -> [a] -> [[a]]
    -- windows of length n, starting every step elements, dropping any
    --  incomplete window at the end
    """  #324 (line in Coconut source)
    _coconut_where_items_4 = xs if (isinstance)(xs, (str, tuple, list)) else list(xs)  #326 (line in Coconut source)


    return [_coconut_where_items_4[i:i + n] for i in range(0, len(_coconut_where_items_4) - n + 1, step)]  #325 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(divvy)  #319 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def mapSplitter(func: _coconut.typing.Callable[[T.Any], T.Any], s: Splitter) -> Splitter:  #329 (line in Coconut source)
    """
    mapSplitter :: (b -> a) -> Splitter a -> Splitter b
    -- a splitter that looks for its delimiters in func of each element
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(s._replace)(matcher=lambda xs, i: s.matcher(T.cast(T.Any, map(func, xs)), i))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSplitter)  #329 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def startsWithOneOf(elts: _coconut.typing.Iterable[T.Any]) -> Splitter:  #337 (line in Coconut source)
    """
    startsWithOneOf :: Eq a => [a] -> Splitter a
    -- splits before each of elts, keeping it
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of((dropInitBlank))(  #342 (line in Coconut source)
        (keepDelimsL)(  #344 (line in Coconut source)
        oneOf(elts)))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startsWithOneOf)  #337 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def endsWithOneOf(elts: _coconut.typing.Iterable[T.Any]) -> Splitter:  #349 (line in Coconut source)
    """
    endsWithOneOf :: Eq a => [a] -> Splitter a
    -- splits after each of elts, keeping it
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of((dropFinalBlank))(  #354 (line in Coconut source)
        (keepDelimsR)(  #356 (line in Coconut source)
        oneOf(elts)))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endsWithOneOf)  #349 (line in Coconut source)


def chop(func: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], (_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]])], xs: _coconut.typing.Sequence[T.Any]) -> T.List[T.Any]:  #361 (line in Coconut source)
    """
    chop :: ([a] -> (b, [a])) -> [a] -> [b]
    -- func takes a piece off the front of xs, over and over
    """  #365 (line in Coconut source)
    return (list)(unfold(lambda rest: func(rest) if rest else None, xs))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chop)  #361 (line in Coconut source)


__all__ = [  #369 (line in Coconut source)
    "Splitter",  #370 (line in Coconut source)
    "onSublist",  #371 (line in Coconut source)
    "oneOf",  #372 (line in Coconut source)
    "whenElt",  #373 (line in Coconut source)
    "defaultSplitter",  #374 (line in Coconut source)
    "dropDelims",  #375 (line in Coconut source)
    "keepDelimsL",  #376 (line in Coconut source)
    "keepDelimsR",  #377 (line in Coconut source)
    "condense",  #378 (line in Coconut source)
    "dropInitBlank",  #379 (line in Coconut source)
    "dropFinalBlank",  #380 (line in Coconut source)
    "dropInnerBlanks",  #381 (line in Coconut source)
    "dropBlanks",  #382 (line in Coconut source)
    "startsWith",  #383 (line in Coconut source)
    "endsWith",  #384 (line in Coconut source)
    "split",  #385 (line in Coconut source)
    "splitOn",  #386 (line in Coconut source)
    "splitOneOf",  #387 (line in Coconut source)
    "splitWhen",  #388 (line in Coconut source)
    "endBy",  #389 (line in Coconut source)
    "endByOneOf",  #390 (line in Coconut source)
    "wordsBy",  #391 (line in Coconut source)
    "linesBy",  #392 (line in Coconut source)
    "chunksOf",  #393 (line in Coconut source)
    "splitPlaces",  #394 (line in Coconut source)
    "splitPlacesBlanks",  #395 (line in Coconut source)
    "divvy",  #396 (line in Coconut source)
    "mapSplitter",  #397 (line in Coconut source)
    "startsWithOneOf",  #398 (line in Coconut source)
    "endsWithOneOf",  #399 (line in Coconut source)
    "chop"]  #400 (line in Coconut source)
