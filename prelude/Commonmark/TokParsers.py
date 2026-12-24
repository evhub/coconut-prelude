#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x53fa45d4

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Commonmark/TokParsers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.TokParsers: parsers of tokens (Text.Parsec's, on a list of Toks).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
import itertools as _itertools  #6 (line in Coconut source)

from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.Commonmark.Tokens import LineEnd  #9 (line in Coconut source)
from prelude.Commonmark.Tokens import Spaces  #9 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #9 (line in Coconut source)
from prelude.Commonmark.Tokens import Tok  #9 (line in Coconut source)
from prelude.Commonmark.Tokens import TokType  #9 (line in Coconut source)
from prelude.Commonmark.Tokens import WordChars  #9 (line in Coconut source)
from prelude.Commonmark.Tokens import posLT  #9 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #10 (line in Coconut source)
from prelude.Text.Parsec import SourcePos  #10 (line in Coconut source)
from prelude.Text.Parsec import _Err  #10 (line in Coconut source)
from prelude.Text.Parsec import _Error  #10 (line in Coconut source)
from prelude.Text.Parsec import _Ok  #10 (line in Coconut source)
from prelude.Text.Parsec import _Prim  #10 (line in Coconut source)
from prelude.Text.Parsec import _State  #10 (line in Coconut source)
from prelude.Text.Parsec import _unknown  #10 (line in Coconut source)
from prelude.Text.Parsec import incSourceColumn  #10 (line in Coconut source)
from prelude.Text.Parsec import updatePosString  #10 (line in Coconut source)


# These are written as functions of the parser's state, rather than with
# Parsec's combinators, since they're most of what happens to each token.


@_coconut_tco  #28 (line in Coconut source)
def _next_pos(st: _State, at: int) -> SourcePos:  #28 (line in Coconut source)
    """Where the token after the one at an index is."""  #29 (line in Coconut source)
    if at + 1 < len(st.inp):  #30 (line in Coconut source)
        return st.inp[at + 1].tokPos  #30 (line in Coconut source)
    return _coconut_tail_call_of(updatePosString)(st.inp[at].tokPos, st.inp[at].tokContents)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_pos)  #28 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def _failed(st: _State, idx: int, consumed: bool=False) -> _Error:  #33 (line in Coconut source)
    return _coconut_tail_call_of(_Error)(_Err(idx, (), st), consumed)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #33 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def _moved(x: T.Any, st: _State, start: int, end: int) -> _Ok:  #36 (line in Coconut source)
    """That a parser went on from start to end, with the result x."""  #37 (line in Coconut source)
    if start == end:  #38 (line in Coconut source)
        return _coconut_tail_call_of(_Ok)(x, end, st, _unknown(end, st))  #39 (line in Coconut source)
    there = st._replace(pos=_next_pos(st, end - 1 - st.base), start=end)  #40 (line in Coconut source)
    return _coconut_tail_call_of(_Ok)(x, end, there, _unknown(end, there))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moved)  #36 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def _satisfy(test: _coconut.typing.Callable[[Tok], bool], st: _State, idx: int) -> _coconut.typing.Union[_Ok, _Error]:  #44 (line in Coconut source)
    at = idx - st.base  #45 (line in Coconut source)
    if at < len(st.inp) and test(st.inp[at]):  #46 (line in Coconut source)
        return _coconut_tail_call_of(_moved)(st.inp[at], st, idx, idx + 1)  #47 (line in Coconut source)
    return _coconut_tail_call_of(_failed)(st, idx)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_satisfy)  #44 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def satisfyTok(test: _coconut.typing.Callable[[Tok], bool]) -> Parsec[Tok]:  #51 (line in Coconut source)
    """
    satisfyTok :: (Tok -> Bool) -> ParsecT [Tok] s m Tok
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(_Prim)(_coconut_partial(_satisfy, test))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfyTok)  #51 (line in Coconut source)


def _run_of(test: _coconut.typing.Callable[[Tok], bool], st: _State, idx: int) -> int:  #58 (line in Coconut source)
    """The index after the tokens from idx on that satisfy test."""  #59 (line in Coconut source)
    return next((i for i in range(idx - st.base, len(st.inp)) if not test(st.inp[i])), len(st.inp)) + st.base  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_of)  #58 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def takeWhileTok(test: _coconut.typing.Callable[[Tok], bool]) -> Parsec[T.List[Tok]]:  #63 (line in Coconut source)
    """
    takeWhileTok :: (Tok -> Bool) -> ParsecT [Tok] s m [Tok]
    -- many(satisfyTok(test)), but faster (this one isn't in Haskell's)
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(_Prim)(lambda st, idx: _taken(st, idx, _run_of(test, st, idx)))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileTok)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _taken(st: _State, start: int, end: int) -> _Ok:  #71 (line in Coconut source)
    return _coconut_tail_call_of(_moved)(list(st.inp[start - st.base:end - st.base]), st, start, end)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_taken)  #71 (line in Coconut source)


def hasType(kind: TokType, tok: Tok) -> bool:  #75 (line in Coconut source)
    """
    hasType :: TokType -> Tok -> Bool
    """  #78 (line in Coconut source)
    return tok.tokType == kind  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasType)  #75 (line in Coconut source)


def isSymbol(char: str, tok: Tok) -> bool:  #82 (line in Coconut source)
    return tok.tokContents == char and (isinstance)(tok.tokType, Symbol)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSymbol)  #82 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def textIs(test: _coconut.typing.Callable[[str], bool], tok: Tok) -> bool:  #85 (line in Coconut source)
    """
    textIs :: (Text -> Bool) -> Tok -> Bool
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(test)(tok.tokContents)  #89 (line in Coconut source)


#: anyTok :: ParsecT [Tok] s m Tok
if not TYPE_CHECKING: _coconut_lazy_annotate_def(textIs)  #85 (line in Coconut source)


anyTok: Parsec[Tok] = satisfyTok(const(True))  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)

#: anySymbol :: ParsecT [Tok] s m Tok
anySymbol: Parsec[Tok] = satisfyTok(lambda tok: (isinstance)(tok.tokType, Symbol))  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)

#: lineEnd :: ParsecT [Tok] s m Tok
lineEnd: Parsec[Tok] = satisfyTok(lambda tok: (isinstance)(tok.tokType, LineEnd))  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)

#: spaceTok :: ParsecT [Tok] s m Tok
spaceTok: Parsec[Tok] = satisfyTok(lambda tok: (isinstance)(tok.tokType, Spaces))  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def symbol(char: str) -> Parsec[Tok]:  #105 (line in Coconut source)
    """
    symbol :: Char -> ParsecT [Tok] s m Tok
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(satisfyTok)(_coconut_partial(isSymbol, char))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def symbols(char: str) -> Parsec[T.List[Tok]]:  #112 (line in Coconut source)
    """
    symbols :: Char -> ParsecT [Tok] s m [Tok]
    -- many(symbol(char)) (this one isn't in Haskell's)
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(takeWhileTok)(_coconut_partial(isSymbol, char))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbols)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def oneOfToks(kinds: _coconut.typing.Iterable[TokType]) -> Parsec[Tok]:  #120 (line in Coconut source)
    """
    oneOfToks :: [TokType] -> ParsecT [Tok] s m Tok
    """  #123 (line in Coconut source)
    _coconut_where_found_0 = frozenset(kinds)  #125 (line in Coconut source)


    return _coconut_tail_call_of(satisfyTok)(lambda tok: tok.tokType in _coconut_where_found_0)  #124 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOfToks)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def noneOfToks(kinds: _coconut.typing.Iterable[TokType]) -> Parsec[Tok]:  #128 (line in Coconut source)
    """
    noneOfToks :: [TokType] -> ParsecT [Tok] s m Tok
    """  #131 (line in Coconut source)
    _coconut_where_found_1 = frozenset(kinds)  #133 (line in Coconut source)


    return _coconut_tail_call_of(satisfyTok)(lambda tok: tok.tokType not in _coconut_where_found_1)  #132 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOfToks)  #128 (line in Coconut source)


def _is_white(tok: Tok) -> bool:  #136 (line in Coconut source)
    return (isinstance)(tok.tokType, (Spaces, LineEnd))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_white)  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _whitespace(st: _State, idx: int) -> _coconut.typing.Union[_Ok, _Error]:  #139 (line in Coconut source)
    end = _run_of(_is_white, st, idx)  #140 (line in Coconut source)
    if end > idx:  #141 (line in Coconut source)
        return _coconut_tail_call_of(_taken)(st, idx, end)  #141 (line in Coconut source)
    return _coconut_tail_call_of(_failed)(st, idx)  #141 (line in Coconut source)


#: whitespace :: ParsecT [Tok] s m [Tok]
#: -- one or more spaces and line endings
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whitespace)  #139 (line in Coconut source)


whitespace: Parsec[T.List[Tok]] = _Prim(_whitespace)  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def satisfyWord(test: _coconut.typing.Callable[[str], bool]) -> Parsec[Tok]:  #149 (line in Coconut source)
    """
    satisfyWord :: (Text -> Bool) -> ParsecT [Tok] s m Tok
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(satisfyTok)(lambda tok: (isinstance)(tok.tokType, WordChars) and test(tok.tokContents))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfyWord)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def skipWhile(test: _coconut.typing.Callable[[Tok], bool]) -> Parsec[Unit]:  #156 (line in Coconut source)
    """
    skipWhile :: (Tok -> Bool) -> ParsecT [Tok] u m ()
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(_Prim)(lambda st, idx: _moved((), st, idx, _run_of(test, st, idx)))  #160 (line in Coconut source)


#: skipSpaces :: ParsecT [Tok] u m ()
#: -- skipWhile(hasType$(Spaces())) (this one isn't in Haskell's)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipWhile)  #156 (line in Coconut source)


skipSpaces: Parsec[Unit] = skipWhile(lambda tok: (isinstance)(tok.tokType, Spaces))  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)


# Columns of spaces, some of which can be part of a tab:


@_coconut_tco  #171 (line in Coconut source)
def _gobble(need_all: bool, columns: int, st: _State, idx: int) -> _coconut.typing.Union[_Ok, _Error]:  #171 (line in Coconut source)
    end = _run_of(lambda tok: (isinstance)(tok.tokType, Spaces), st, idx)  #172 (line in Coconut source)
    before = _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (0,), lambda: scan((_coconut.operator.add), (_width(st, i - st.base) for i in range(idx, end))))))  #173 (line in Coconut source)
# how many tokens are used whole, and how many columns those have
    whole, used = [(i, n) for i, n in enumerate(before) if n <= columns][-1]  #175 (line in Coconut source)
    stop = idx + whole  #176 (line in Coconut source)
    if used == columns or stop == end:  #177 (line in Coconut source)
        if need_all and used < columns:  #178 (line in Coconut source)
            return _coconut_tail_call_of(_failed)(st, idx)  #178 (line in Coconut source)
        return _coconut_tail_call_of(_moved)(used, st, idx, stop)  #178 (line in Coconut source)
    at = stop - st.base  #179 (line in Coconut source)
    tok = st.inp[at]  #180 (line in Coconut source)
    pos = incSourceColumn(tok.tokPos, columns - used)  #181 (line in Coconut source)
    split = Tok(Spaces(), pos, " " * (_width(st, at) - (columns - used)))  #182 (line in Coconut source)
# (the index goes up, since part of a token was used)
    there = _State([split, *st.inp[at + 1:]], stop + 1, pos, stop + 1, st.user)  #184 (line in Coconut source)
    return _coconut_tail_call_of(_Ok)(columns, stop + 1, there, _unknown(stop + 1, there))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gobble)  #171 (line in Coconut source)


def _width(st: _State, at: int) -> int:  #188 (line in Coconut source)
    return _next_pos(st, at).sourceColumn - st.inp[at].tokPos.sourceColumn  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #188 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def gobbleSpaces(columns: int) -> Parsec[int]:  #191 (line in Coconut source)
    """
    gobbleSpaces :: Int -> ParsecT [Tok] u m Int
    -- exactly this many columns of spaces, which can be part of a tab
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(_Prim)(_coconut_partial(_gobble, True, columns))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gobbleSpaces)  #191 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def gobbleUpToSpaces(columns: int) -> Parsec[int]:  #199 (line in Coconut source)
    """
    gobbleUpToSpaces :: Int -> ParsecT [Tok] u m Int
    -- this many columns of spaces at most, and how many there were
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(_Prim)(_coconut_partial(_gobble, False, columns))  #204 (line in Coconut source)


#: nonindentSpaces :: ParsecT [Tok] u m ()
#: -- up to three
if not TYPE_CHECKING: _coconut_lazy_annotate_def(gobbleUpToSpaces)  #199 (line in Coconut source)


nonindentSpaces: Parsec[Unit] = gobbleUpToSpaces(3).__fmap__(const(()))  #209 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)


# What a parser went over:


_here: Parsec[(_coconut.typing.Tuple[_State, int])] = _Prim(lambda st, idx: _Ok((st, idx), idx, st, _unknown(idx, st)))  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #215 (line in Coconut source)


def _between(start: _State, start_idx: int, end: _State) -> T.List[Tok]:  #218 (line in Coconut source)
# (which can be part of a token, if that was a tab, so the end is a position)
    return list(_itertools.takewhile(  #220 (line in Coconut source)
        lambda tok: posLT(tok.tokPos, end.pos), (start.inp[i] for i in range(start_idx - start.base, len(start.inp)))))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #218 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #225 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def withRaw(p: Parsec[_coconut_typevar_A_0]) -> Parsec[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.List[Tok]])]:  #225 (line in Coconut source)
    """
    withRaw :: ParsecT [Tok] s m a -> ParsecT [Tok] s m (a, [Tok])
    -- p's result, and the tokens that it went over
    """  #229 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #230 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)
        _coconut_match_check_0 = False  #230 (line in Coconut source)
        if TYPE_CHECKING:  #230 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #230 (line in Coconut source)
            _coconut_match_set_name_idx = _coconut_sentinel  #230 (line in Coconut source)
            start = _coconut_sentinel  #230 (line in Coconut source)
            idx = _coconut_sentinel  #230 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
        if _coconut_match_args_len == 1:  #230 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #230 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #230 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_0[0]  #230 (line in Coconut source)
                _coconut_match_set_name_idx = _coconut_match_temp_0[1]  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_0 = True  #230 (line in Coconut source)
        if _coconut_match_check_0:  #230 (line in Coconut source)
            start = _coconut_match_set_name_start  #230 (line in Coconut source)
            idx = _coconut_match_set_name_idx  #230 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #230 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_here.__bind__(def ((start, idx)) => p.__bind__(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #230 (line in Coconut source)
        if _coconut_match_check_0 is False:  #230 (line in Coconut source)
            raise _coconut_FunctionMatchError('_here.__bind__(def ((start, idx)) => p.__bind__(', _coconut_match_args, _coconut_match_kwargs)  #230 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                x = _coconut.typing.cast(_coconut.typing.Any, None)  #231 (line in Coconut source)
            else:  #230 (line in Coconut source)
                try: x = _coconut_lambda_locals_0['x'] if 'x' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #230 (line in Coconut source)
                except _coconut.NameError: pass  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((x, _between(start, idx, end))) for [end, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #231 (line in Coconut source)
            else:  #230 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #230 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)
                    _coconut_match_check_1 = False  #230 (line in Coconut source)
                    if TYPE_CHECKING:  #230 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_sentinel  #230 (line in Coconut source)
                        end = _coconut_sentinel  #230 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #231 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #230 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #230 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #230 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_1[0]  #230 (line in Coconut source)
                            if not _coconut_match_kwargs:  #230 (line in Coconut source)
                                _coconut_match_check_1 = True  #230 (line in Coconut source)
                    if _coconut_match_check_1:  #230 (line in Coconut source)
                        end = _coconut_match_set_name_end  #230 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #230 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'x => _here.__fmap__(def ((end, _)) => (x, _between(start, idx, end)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #230 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #230 (line in Coconut source)
                        raise _coconut_FunctionMatchError('x => _here.__fmap__(def ((end, _)) => (x, _between(start, idx, end)))', _coconut_match_args, _coconut_match_kwargs)  #230 (line in Coconut source)
                    return (x, _between(start, idx, end))  #231 (line in Coconut source)

            return _coconut_lambda_1  #230 (line in Coconut source)
        return _coconut_tail_call_of(p.__bind__)(  #230 (line in Coconut source)
            lambda x: _here.__fmap__(((lambda _coconut_lambda_arg_0: ([((x, _between(start, idx, end))) for [end, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, ))))))  #231 (line in Coconut source)

    return _coconut_tail_call_of(_here.__bind__)(_coconut_lambda_0)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRaw)  #225 (line in Coconut source)


def isOneOfCI(words: _coconut.typing.Iterable[str], word: str) -> bool:  #235 (line in Coconut source)
    """
    isOneOfCI :: [Text] -> Text -> Bool
    -- whether one of words (in lowercase) is this one, whatever its case
    """  #239 (line in Coconut source)
    return word.lower() in words  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOneOfCI)  #235 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def skipManyTill(p: Parsec[T.Any], stop: Parsec[T.Any]) -> Parsec[Unit]:  #243 (line in Coconut source)
    """
    skipManyTill :: ParsecT s u m a -> ParsecT s u m b -> ParsecT s u m ()
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(stop.__fmap__(const(())).__alt__)(p.__bind__(lambda _: skipManyTill(p, stop)))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipManyTill)  #243 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def _blank_line(st: _State, idx: int) -> _coconut.typing.Union[_Ok, _Error]:  #250 (line in Coconut source)
    at = _run_of(lambda tok: (isinstance)(tok.tokType, Spaces), st, idx) - st.base  #251 (line in Coconut source)
    ends = at < len(st.inp) and (isinstance)(st.inp[at].tokType, LineEnd)  #252 (line in Coconut source)
    if ends:  #253 (line in Coconut source)
        return _coconut_tail_call_of(_moved)((), st, idx, at + st.base + 1)  #253 (line in Coconut source)
    return _coconut_tail_call_of(_failed)(st, idx)  #253 (line in Coconut source)


#: blankLine :: ParsecT [Tok] s m ()
#: -- spaces, and the end of the line
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blank_line)  #250 (line in Coconut source)


blankLine: Parsec[Unit] = _Prim(_blank_line)  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #258 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _rest_of_line(st: _State, idx: int) -> _Ok:  #261 (line in Coconut source)
    _coconut_where_end_0 = _run_of(lambda tok: not (isinstance)(tok.tokType, LineEnd), st, idx)  #263 (line in Coconut source)


#: restOfLine :: ParsecT [Tok] s m [Tok]
#: -- with its ending
    return _coconut_tail_call_of(_taken)(st, idx, min(_coconut_where_end_0 + 1, st.base + len(st.inp)))  #262 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rest_of_line)  #261 (line in Coconut source)


restOfLine: Parsec[T.List[Tok]] = _Prim(_rest_of_line)  #268 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #268 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def guard_(ok: T.Any) -> Parsec[Unit]:  #271 (line in Coconut source)
    """guard, for these parsers."""  #272 (line in Coconut source)
    return _coconut_tail_call_of(_Prim)(lambda st, idx: _Ok((), idx, st, _unknown(idx, st)) if ok else _failed(st, idx))  #273 (line in Coconut source)


#: atLineEnd :: ParsecT [Tok] s m ()
#: -- whether the line, or the input, ends here (this one isn't in Haskell's)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard_)  #271 (line in Coconut source)


atLineEnd: Parsec[Unit] = _Prim(lambda st, idx: (  #278 (line in Coconut source)
    _Ok((), idx, st, _unknown(idx, st))  #279 (line in Coconut source)
    if idx - st.base >= len(st.inp) or (isinstance)(st.inp[idx - st.base].tokType, LineEnd)  #280 (line in Coconut source)
    else _failed(st, idx)))  #281 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #278 (line in Coconut source)


__all__ = [  #285 (line in Coconut source)
    "satisfyTok",  #286 (line in Coconut source)
    "takeWhileTok",  #287 (line in Coconut source)
    "hasType",  #288 (line in Coconut source)
    "isSymbol",  #289 (line in Coconut source)
    "textIs",  #290 (line in Coconut source)
    "anyTok",  #291 (line in Coconut source)
    "anySymbol",  #292 (line in Coconut source)
    "lineEnd",  #293 (line in Coconut source)
    "spaceTok",  #294 (line in Coconut source)
    "symbol",  #295 (line in Coconut source)
    "symbols",  #296 (line in Coconut source)
    "oneOfToks",  #297 (line in Coconut source)
    "noneOfToks",  #298 (line in Coconut source)
    "whitespace",  #299 (line in Coconut source)
    "satisfyWord",  #300 (line in Coconut source)
    "skipWhile",  #301 (line in Coconut source)
    "skipSpaces",  #302 (line in Coconut source)
    "gobbleSpaces",  #303 (line in Coconut source)
    "gobbleUpToSpaces",  #304 (line in Coconut source)
    "nonindentSpaces",  #305 (line in Coconut source)
    "withRaw",  #306 (line in Coconut source)
    "isOneOfCI",  #307 (line in Coconut source)
    "skipManyTill",  #308 (line in Coconut source)
    "blankLine",  #309 (line in Coconut source)
    "restOfLine",  #310 (line in Coconut source)
    "guard_",  #311 (line in Coconut source)
    "atLineEnd"]  #312 (line in Coconut source)
