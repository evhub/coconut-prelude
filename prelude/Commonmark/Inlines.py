#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd21d64ca

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/Commonmark/Inlines.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Inlines: parsing what's inside of a block. Its tokens are parsed to
chunks, which are either finished or delimiters (`*`, `_`, `[`, `]`, …), and
then links and emphasis are found among those, by CommonMark's rules.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.instances import defines  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Commonmark.Entity import charEntity  #13 (line in Coconut source)
from prelude.Commonmark.Entity import numEntity  #13 (line in Coconut source)
from prelude.Commonmark.Entity import pEntity  #13 (line in Coconut source)
from prelude.Commonmark.Entity import unEntity  #13 (line in Coconut source)
from prelude.Data.Maybe import isJust  #14 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import LinkInfo  #15 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import ReferenceMap  #15 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import lookupReference  #15 (line in Coconut source)
from prelude.Commonmark.Tag import Enders  #16 (line in Coconut source)
from prelude.Commonmark.Tag import endersOf  #16 (line in Coconut source)
from prelude.Commonmark.Tag import htmlTag  #16 (line in Coconut source)
from prelude.Commonmark.Tokens import LineEnd  #17 (line in Coconut source)
from prelude.Commonmark.Tokens import Spaces  #17 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #17 (line in Coconut source)
from prelude.Commonmark.Tokens import Tok  #17 (line in Coconut source)
from prelude.Commonmark.Tokens import TokType  #17 (line in Coconut source)
from prelude.Commonmark.Tokens import UnicodeSpace  #17 (line in Coconut source)
from prelude.Commonmark.Tokens import WordChars  #17 (line in Coconut source)
from prelude.Commonmark.Tokens import posEq  #17 (line in Coconut source)
from prelude.Commonmark.Tokens import posLE  #17 (line in Coconut source)
from prelude.Commonmark.Tokens import posLT  #17 (line in Coconut source)
from prelude.Commonmark.Tokens import untokenize  #17 (line in Coconut source)
from prelude.Commonmark.TokParsers import anyTok  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import lineEnd  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyTok  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyWord  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbols  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import takeWhileTok  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import whitespace  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import withRaw  #30 (line in Coconut source)
from prelude.Commonmark.TokParsers import _failed  #42 (line in Coconut source)
from prelude.Commonmark.TokParsers import _moved  #42 (line in Coconut source)
from prelude.Commonmark.Types import Attributes  #43 (line in Coconut source)
from prelude.Commonmark.Types import Format  #43 (line in Coconut source)
from prelude.Commonmark.Types import SourcePos  #43 (line in Coconut source)
from prelude.Commonmark.Types import SourceRange  #43 (line in Coconut source)
from prelude.Commonmark.Types import addAttributes  #43 (line in Coconut source)
from prelude.Commonmark.Types import code  #43 (line in Coconut source)
from prelude.Commonmark.Types import emph  #43 (line in Coconut source)
from prelude.Commonmark.Types import entity  #43 (line in Coconut source)
from prelude.Commonmark.Types import escapedChar  #43 (line in Coconut source)
from prelude.Commonmark.Types import image  #43 (line in Coconut source)
from prelude.Commonmark.Types import incSourceColumn  #43 (line in Coconut source)
from prelude.Commonmark.Types import lineBreak  #43 (line in Coconut source)
from prelude.Commonmark.Types import link  #43 (line in Coconut source)
from prelude.Commonmark.Types import noContent  #43 (line in Coconut source)
from prelude.Commonmark.Types import ranged  #43 (line in Coconut source)
from prelude.Commonmark.Types import rawInline  #43 (line in Coconut source)
from prelude.Commonmark.Types import softBreak  #43 (line in Coconut source)
from prelude.Commonmark.Types import str_  #43 (line in Coconut source)
from prelude.Commonmark.Types import strong  #43 (line in Coconut source)
from prelude.Text.Parsec import _Error  #64 (line in Coconut source)
from prelude.Text.Parsec import _Ok  #64 (line in Coconut source)
from prelude.Text.Parsec import _Prim  #64 (line in Coconut source)
from prelude.Text.Parsec import _State  #64 (line in Coconut source)
from prelude.Text.Parsec import _parse  #64 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #64 (line in Coconut source)
from prelude.Text.Parsec import ParseError  #64 (line in Coconut source)
from prelude.Text.Parsec import choice  #64 (line in Coconut source)
from prelude.Text.Parsec import eof  #64 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #64 (line in Coconut source)
from prelude.Text.Parsec import getState  #64 (line in Coconut source)
from prelude.Text.Parsec import lazy  #64 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #64 (line in Coconut source)
from prelude.Text.Parsec import many  #64 (line in Coconut source)
from prelude.Text.Parsec import many1  #64 (line in Coconut source)
from prelude.Text.Parsec import option  #64 (line in Coconut source)
from prelude.Text.Parsec import optional  #64 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #64 (line in Coconut source)
from prelude.Text.Parsec import runParser  #64 (line in Coconut source)
from prelude.Text.Parsec import setPosition  #64 (line in Coconut source)
from prelude.Text.Parsec import try_  #64 (line in Coconut source)
from prelude.Text.Parsec import updateState  #64 (line in Coconut source)


# What can be added to the syntax:


class FormattingSpec(_coconut.typing.NamedTuple("FormattingSpec", [("formattingDelimChar", 'str'), ("formattingIntraWord", 'bool'), ("formattingIgnorePunctuation", 'bool'), ("formattingSingleMatch", 'Maybe[_coconut.typing.Callable[[T.Any], T.Any]]'), ("formattingDoubleMatch", 'Maybe[_coconut.typing.Callable[[T.Any], T.Any]]'), ("formattingWhenUnmatched", 'str')])):  #93 (line in Coconut source)
    """
    data FormattingSpec il = FormattingSpec
      { formattingDelimChar :: Char            -- the character around the text
      , formattingIntraWord :: Bool            -- whether it can be inside a word
      , formattingIgnorePunctuation :: Bool    -- whether punctuation next to it doesn't matter
      , formattingSingleMatch :: Maybe (il -> il)  -- what one of them on each side means
      , formattingDoubleMatch :: Maybe (il -> il)  -- what two of them mean
      , formattingWhenUnmatched :: Char        -- what to show for one without a match
      }
    """  #110 (line in Coconut source)


    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('formattingDelimChar', 'formattingIntraWord', 'formattingIgnorePunctuation', 'formattingSingleMatch', 'formattingDoubleMatch', 'formattingWhenUnmatched')  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        formattingDelimChar: str  #93 (line in Coconut source)
        formattingIntraWord: bool  #93 (line in Coconut source)
        formattingIgnorePunctuation: bool  #93 (line in Coconut source)
        formattingSingleMatch: Maybe[_coconut.typing.Callable[[T.Any], T.Any]]  #93 (line in Coconut source)
        formattingDoubleMatch: Maybe[_coconut.typing.Callable[[T.Any], T.Any]]  #93 (line in Coconut source)
        formattingWhenUnmatched: str  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formattingDelimChar, formattingIntraWord, formattingIgnorePunctuation, formattingSingleMatch, formattingDoubleMatch, formattingWhenUnmatched,) = _coconut.data_field_getters(6)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formattingDelimChar', 'formattingIntraWord', 'formattingIgnorePunctuation', 'formattingSingleMatch', 'formattingDoubleMatch', 'formattingWhenUnmatched'))  #93 (line in Coconut source)

class BracketedSpec(_coconut.typing.NamedTuple("BracketedSpec", [("bracketedName", 'str'), ("bracketedNests", 'bool'), ("bracketedPrefix", 'Maybe[str]'), ("bracketedSuffixEnd", 'Maybe[str]'), ("bracketedSuffix", '_coconut.typing.Callable[[ReferenceMap, str], Parsec[_coconut.typing.Callable[[T.Any], T.Any]]]')])):  #113 (line in Coconut source)
    """
    data BracketedSpec il = BracketedSpec
      { bracketedName :: Text
      , bracketedNests :: Bool             -- whether it can be inside another
      , bracketedPrefix :: Maybe Char      -- what's before the "["
      , bracketedSuffixEnd :: Maybe Char   -- what's at the end of the suffix
      , bracketedSuffix :: ReferenceMap -> Text -> Parsec [Tok] () (il -> il)
      }
    -- the suffix is what comes after the "]". It gets the text in the brackets
    --  (which can be a label), and gives a function of what that was parsed to
    """  #130 (line in Coconut source)


    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('bracketedName', 'bracketedNests', 'bracketedPrefix', 'bracketedSuffixEnd', 'bracketedSuffix')  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        bracketedName: str  #113 (line in Coconut source)
        bracketedNests: bool  #113 (line in Coconut source)
        bracketedPrefix: Maybe[str]  #113 (line in Coconut source)
        bracketedSuffixEnd: Maybe[str]  #113 (line in Coconut source)
        bracketedSuffix: _coconut.typing.Callable[[ReferenceMap, str], Parsec[_coconut.typing.Callable[[T.Any], T.Any]]]  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bracketedName, bracketedNests, bracketedPrefix, bracketedSuffixEnd, bracketedSuffix,) = _coconut.data_field_getters(5)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bracketedName', 'bracketedNests', 'bracketedPrefix', 'bracketedSuffixEnd', 'bracketedSuffix'))  #113 (line in Coconut source)

class InlineParserSpec(_coconut.typing.NamedTuple("InlineParserSpec", [("inlineParserStartsWith", 'Maybe[T.Tuple[TokType, ...]]'), ("inlineParserParser", 'InlineParser[T.Any]')])):  #133 (line in Coconut source)
    """
    data InlineParserSpec m a = InlineParserSpec
      { inlineParserStartsWith :: Maybe [TokType], inlineParserParser :: InlineParser m a }
    -- a parser, and the kinds of tokens that it can start with
    """  #138 (line in Coconut source)


    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('inlineParserStartsWith', 'inlineParserParser')  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        inlineParserStartsWith: Maybe[T.Tuple[TokType, ...]]  #133 (line in Coconut source)
        inlineParserParser: InlineParser[T.Any]  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inlineParserStartsWith, inlineParserParser,) = _coconut.data_field_getters(2)  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inlineParserStartsWith', 'inlineParserParser'))  #133 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #141 (line in Coconut source)
if TYPE_CHECKING:  #141 (line in Coconut source)
    InlineParser = _coconut.TypeAliasType("InlineParser", 'Parsec[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    InlineParser = _coconut_type_alias('InlineParser', 'Parsec[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #141 (line in Coconut source)



def anyTokenStart(p: InlineParser[T.Any]) -> InlineParserSpec:  #144 (line in Coconut source)
    """
    anyTokenStart :: InlineParser m a -> InlineParserSpec m a
    """  #147 (line in Coconut source)
    return InlineParserSpec(nothing, p)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyTokenStart)  #144 (line in Coconut source)


def startsWith(kinds: _coconut.typing.Iterable[TokType], p: InlineParser[T.Any]) -> InlineParserSpec:  #151 (line in Coconut source)
    """
    startsWith :: [TokType] -> InlineParser m a -> InlineParserSpec m a
    """  #154 (line in Coconut source)
    return InlineParserSpec(Just(tuple(kinds)), p)  #155 (line in Coconut source)


# The parser's state:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startsWith)  #151 (line in Coconut source)


class IPState(_coconut.typing.NamedTuple("IPState", [("ipOutput", 'T.Any'), ("backtickSpans", 'frozendict[int, T.Tuple[SourcePos, ...]]'), ("ipReferenceMap", 'ReferenceMap'), ("precedingTokTypes", 'T.Dict[SourcePos, TokType]'), ("attributeParser", 'InlineParser[Attributes]'), ("ipEnders", 'Enders')])):  #161 (line in Coconut source)
    """
    data IPState m
    -- the state of an InlineParser. ipOutput is the type to parse to
    """  #172 (line in Coconut source)


#: getOutput :: InlineParser m (Proxy a)
#: -- the type to parse to, which `str_`, `code`, and so on need. (In Haskell,
#: --  it's in the parser's type)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('ipOutput', 'backtickSpans', 'ipReferenceMap', 'precedingTokTypes', 'attributeParser', 'ipEnders')  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        ipOutput: T.Any  #161 (line in Coconut source)
        backtickSpans: frozendict[int, T.Tuple[SourcePos, ...]]  #161 (line in Coconut source)
        ipReferenceMap: ReferenceMap  #161 (line in Coconut source)
        precedingTokTypes: T.Dict[SourcePos, TokType]  #161 (line in Coconut source)
        attributeParser: InlineParser[Attributes]  #161 (line in Coconut source)
        ipEnders: Enders  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ipOutput, backtickSpans, ipReferenceMap, precedingTokTypes, attributeParser, ipEnders,) = _coconut.data_field_getters(6)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ipOutput', 'backtickSpans', 'ipReferenceMap', 'precedingTokTypes', 'attributeParser', 'ipEnders'))  #161 (line in Coconut source)

getOutput: InlineParser[T.Any] = getState.__fmap__(((lambda _coconut_obj: _coconut_obj.ipOutput) if TYPE_CHECKING else _coconut.operator.attrgetter("ipOutput")))  #178 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)

#: getReferenceMap :: InlineParser m ReferenceMap
getReferenceMap: InlineParser[ReferenceMap] = getState.__fmap__(((lambda _coconut_obj: _coconut_obj.ipReferenceMap) if TYPE_CHECKING else _coconut.operator.attrgetter("ipReferenceMap")))  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #181 (line in Coconut source)


@lazy  #184 (line in Coconut source)
@do  #185 (line in Coconut source)
async def _preceding() -> InlineParser[Maybe[TokType]]:  #186 (line in Coconut source)
    pos = await getPosition  #187 (line in Coconut source)
    st = await getState  #188 (line in Coconut source)
    found: _coconut.typing.Optional[TokType] = st.precedingTokTypes.get(pos)  #189 (line in Coconut source)
    return pure(nothing if found is None else Just(found))  #190 (line in Coconut source)


#: getPrecedingTokType :: InlineParser m (Maybe TokType)
#: -- what's before a delimiter, or a word that comes after a symbol

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_preceding)  #184 (line in Coconut source)


getPrecedingTokType: InlineParser[Maybe[TokType]] = _preceding  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)


# Chunks:


class _coconut_union_ChunkType(_coconut.union_base):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    if TYPE_CHECKING:  #201 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Delim], _coconut.typing.Type[Parsed], _coconut.typing.Type[AddAttributes]], ...]]'  #201 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ChunkType]]'  #201 (line in Coconut source)
    else:  #201 (line in Coconut source)
        _coconut_union_variants = ('Delim', 'Parsed', 'AddAttributes')  #201 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ChunkType'))(_coconut_union_ChunkType)  #201 (line in Coconut source)
class Delim(_coconut_union_ChunkType, _coconut.typing.NamedTuple("Delim", [("delimType", 'str'), ("delimCanOpen", 'bool'), ("delimCanClose", 'bool'), ("delimLength", 'int'), ("delimSpec", '_coconut.typing.Optional[FormattingSpec]')]), _coconut.union_variant):  #202 (line in Coconut source)
    __slots__ = ()  #202 (line in Coconut source)
    _coconut_is_data = True  #202 (line in Coconut source)
    __match_args__ = ('delimType', 'delimCanOpen', 'delimCanClose', 'delimLength', 'delimSpec')  #202 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #202 (line in Coconut source)
    def __eq__(self, other):  #202 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #202 (line in Coconut source)
    def __hash__(self):  #202 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #202 (line in Coconut source)
    if not TYPE_CHECKING:  #202 (line in Coconut source)
        delimType: str  #202 (line in Coconut source)
        delimCanOpen: bool  #202 (line in Coconut source)
        delimCanClose: bool  #202 (line in Coconut source)
        delimLength: int  #202 (line in Coconut source)
        delimSpec: _coconut.typing.Optional[FormattingSpec]  #202 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #202 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #202 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #202 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #202 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #202 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (delimType, delimCanOpen, delimCanClose, delimLength, delimSpec,) = _coconut.data_field_getters(5)  #202 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #202 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('delimType', 'delimCanOpen', 'delimCanClose', 'delimLength', 'delimSpec'))  #202 (line in Coconut source)
class Parsed(_coconut_union_ChunkType, _coconut.typing.NamedTuple("Parsed", [("parsed", 'T.Any')]), _coconut.union_variant):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('parsed',)  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        parsed: T.Any  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parsed,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parsed',))  #209 (line in Coconut source)
class AddAttributes(_coconut_union_ChunkType, _coconut.typing.NamedTuple("AddAttributes", [("added", 'Attributes')]), _coconut.union_variant):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('added',)  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        added: Attributes  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (added,) = _coconut.data_field_getters(1)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('added',))  #210 (line in Coconut source)


if TYPE_CHECKING:  #201 (line in Coconut source)
    ChunkType = Delim | Parsed | AddAttributes  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    _coconut_union_ChunkType.__union_variants__ = (Delim, Parsed, AddAttributes)  #201 (line in Coconut source)
    _coconut_union_ChunkType.__union__ = _coconut_union_ChunkType  #201 (line in Coconut source)
    ChunkType = _coconut_union_ChunkType  #201 (line in Coconut source)

class Chunk(_coconut.typing.NamedTuple("Chunk", [("chunkType", 'ChunkType'), ("chunkPos", 'SourcePos'), ("chunkToks", 'T.List[Tok]')])):  #213 (line in Coconut source)
    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ('chunkType', 'chunkPos', 'chunkToks')  #213 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        chunkType: ChunkType  #213 (line in Coconut source)
        chunkPos: SourcePos  #213 (line in Coconut source)
        chunkToks: T.List[Tok]  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chunkType, chunkPos, chunkToks,) = _coconut.data_field_getters(3)  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chunkType', 'chunkPos', 'chunkToks'))  #213 (line in Coconut source)


if TYPE_CHECKING:  #216 (line in Coconut source)
    Chunks = _coconut.TypeAliasType("Chunks", 'T.List[Chunk]')  # type: _coconut.typing.TypeAlias  #216 (line in Coconut source)
else:  #216 (line in Coconut source)
    Chunks = _coconut_type_alias('Chunks', 'T.List[Chunk]', _coconut.globals())  #216 (line in Coconut source)



def mkInlineParser(  #219 (line in Coconut source)
    output: T.Any,  #220 (line in Coconut source)
    bracketedSpecs: _coconut.typing.Sequence[BracketedSpec],  #221 (line in Coconut source)
    formattingSpecs: _coconut.typing.Sequence[FormattingSpec],  #222 (line in Coconut source)
    parserSpecs: _coconut.typing.Sequence[InlineParserSpec],  #223 (line in Coconut source)
    attributeParsers: _coconut.typing.Sequence[InlineParser[Attributes]],  #224 (line in Coconut source)
    ) -> _coconut.typing.Callable[[ReferenceMap, T.List[Tok]], Either[ParseError, T.Any]]:  #225 (line in Coconut source)
    """
    mkInlineParser :: (Monad m, IsInline a) => [BracketedSpec a] -> [FormattingSpec a] -> [InlineParserSpec m a]
      -> [InlineParser m Attributes] -> ReferenceMap -> [Tok] -> m (Either ParseError a)
    -- first, it's given the type to parse to
    """  #230 (line in Coconut source)
    formats = _formats(formattingSpecs)  #231 (line in Coconut source)
    delimiters = frozenset("[]").union(  #232 (line in Coconut source)
        formats, *(  #233 (line in Coconut source)
            ((maybe)("", ident, spec.bracketedPrefix), (maybe)("", ident, spec.bracketedSuffixEnd))  #235 (line in Coconut source)
            for spec in bracketedSpecs))  #236 (line in Coconut source)
    chunk = _chunk(formats, delimiters, parserSpecs, choice(attributeParsers))  #239 (line in Coconut source)

    @_coconut_tco  #241 (line in Coconut source)
    def chunks(refs: ReferenceMap, toks: T.List[Tok]) -> Either[ParseError, Chunks]:  #241 (line in Coconut source)
        return _coconut_tail_call_of(runParser)(  #242 (line in Coconut source)
            (setPosition(toks[0].tokPos) if toks else pure(())).__bind__(lambda _: many(chunk)).__bind__(  #243 (line in Coconut source)
                lambda found: eof.__fmap__(const(found))),  #244 (line in Coconut source)
            IPState(  #246 (line in Coconut source)
                output,  #247 (line in Coconut source)
                _backticks(toks),  #248 (line in Coconut source)
                refs,  #249 (line in Coconut source)
                _preceding_types(delimiters, toks),  #250 (line in Coconut source)
                choice(attributeParsers),  #251 (line in Coconut source)
                endersOf(toks)),  #252 (line in Coconut source)
            "source",  #254 (line in Coconut source)
            toks)  #255 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunks, None, lambda: {"ReferenceMap": lambda: ReferenceMap, "T": lambda: T, "Tok": lambda: Tok, "Either": lambda: Either, "ParseError": lambda: ParseError, "Chunks": lambda: Chunks})  #241 (line in Coconut source)


    @_coconut_tco  #258 (line in Coconut source)
    def go(refs: ReferenceMap, before: Chunks, toks: T.List[Tok], bottoms: _Bottoms) -> Either[ParseError, Chunks]:  #258 (line in Coconut source)
        while True:  #258 (line in Coconut source)
            _coconut_case_match_to_0 = chunks(refs, toks)  #259 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #260 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #260 (line in Coconut source)
                found = _coconut_sentinel  #260 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right):  #260 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #260 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_0[0]  #260 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #260 (line in Coconut source)
            if _coconut_case_match_check_0:  #260 (line in Coconut source)
                found = _coconut_match_set_name_found  #260 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #260 (line in Coconut source)
                _coconut_case_match_to_1 = processBrackets(output, bracketedSpecs, refs, before + found, bottoms)  #261 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #262 (line in Coconut source)
                if TYPE_CHECKING:  #262 (line in Coconut source)
                    _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #262 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_sentinel  #262 (line in Coconut source)
                    st = _coconut_sentinel  #262 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Left):  #262 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #262 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_1[0]  #262 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #262 (line in Coconut source)
                if _coconut_case_match_check_1:  #262 (line in Coconut source)
                    st = _coconut_match_set_name_st  #262 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #262 (line in Coconut source)
                    right: Cursor = st.rightCursor  #264 (line in Coconut source)
                    rest = ([] if right.center is None else [right.center,]) + _items(right.afters)  #265 (line in Coconut source)
                    try:  #266 (line in Coconut source)
                        _coconut_tre_check_0 = go is _coconut_recursive_func_0  #266 (line in Coconut source)
                    except _coconut.NameError:  #266 (line in Coconut source)
                        _coconut_tre_check_0 = False  #266 (line in Coconut source)
                    if _coconut_tre_check_0:  #266 (line in Coconut source)
                        (refs, before, toks, bottoms,) = (  #266 (line in Coconut source)
                            refs, _items(right.befores)[::-1], [t for c in rest for t in c.chunkToks], st.stackBottoms,)  #267 (line in Coconut source)
                        continue  #266 (line in Coconut source)
                    else:  #266 (line in Coconut source)
                        return _coconut_tail_call_of(go)(  #266 (line in Coconut source)
                            refs, _items(right.befores)[::-1], [t for c in rest for t in c.chunkToks], st.stackBottoms)  #267 (line in Coconut source)

                if _coconut_case_match_check_1 is False:  #269 (line in Coconut source)
                    if TYPE_CHECKING:  #269 (line in Coconut source)
                        done = _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #269 (line in Coconut source)
                        try: assert not _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left)  #269 (line in Coconut source)
                        finally: pass  #269 (line in Coconut source)
                    done = _coconut_case_match_to_1  #269 (line in Coconut source)
                    return _coconut_tail_call_of(T.cast)(T.Any, done)  #270 (line in Coconut source)
            else:  #271 (line in Coconut source)
                if TYPE_CHECKING:  #271 (line in Coconut source)
                    failed = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #271 (line in Coconut source)
                    try: assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #271 (line in Coconut source)
                    finally: pass  #271 (line in Coconut source)
                failed = _coconut_case_match_to_0  #271 (line in Coconut source)
                return failed  #272 (line in Coconut source)
            return None  #258 (line in Coconut source)
    _coconut_recursive_func_0 = go  #258 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"ReferenceMap": lambda: ReferenceMap, "Chunks": lambda: Chunks, "T": lambda: T, "Tok": lambda: Tok, "_Bottoms": lambda: _Bottoms, "Either": lambda: Either, "ParseError": lambda: ParseError})  #258 (line in Coconut source)


    return lambda refs, toks: (fmap)(  #274 (line in Coconut source)
        _coconut_base_compose(_coconut_partial(processEmphasis, output), (_coconut_partial(unChunks, output), 0, False)),  #275 (line in Coconut source)
        go(refs, [], _stripped(toks), frozendict()))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkInlineParser)  #219 (line in Coconut source)


def _is_white(tok: Tok) -> bool:  #279 (line in Coconut source)
    return (isinstance)(tok.tokType, (Spaces, LineEnd))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_white)  #279 (line in Coconut source)


def _stripped(toks: T.List[Tok]) -> T.List[Tok]:  #282 (line in Coconut source)
    _coconut_where_start_0 = next((i for i, tok in enumerate(toks) if not _is_white(tok)), len(toks))  #284 (line in Coconut source)
    _coconut_where_end_0 = next((i + 1 for i in range(len(toks) - 1, _coconut_where_start_0 - 1, -1) if not _is_white(toks[i])), _coconut_where_start_0)  #285 (line in Coconut source)


    return toks[_coconut_where_start_0:_coconut_where_end_0]  #283 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stripped)  #282 (line in Coconut source)


def _formats(specs: _coconut.typing.Sequence[FormattingSpec]) -> T.Dict[str, FormattingSpec]:  #288 (line in Coconut source)
    """The specs by their characters. Two of the same character are joined: one can be for singles, and another for doubles."""  #289 (line in Coconut source)

    @_coconut_tco  #291 (line in Coconut source)
    def joined(later: _coconut.typing.Optional[FormattingSpec], spec: FormattingSpec) -> FormattingSpec:  #291 (line in Coconut source)
        if later is None:  #292 (line in Coconut source)
            return spec  #292 (line in Coconut source)
        return _coconut_tail_call_of(later._replace)(  #292 (line in Coconut source)
            formattingSingleMatch=later.formattingSingleMatch if isJust(  #293 (line in Coconut source)
                later.formattingSingleMatch  #294 (line in Coconut source)
            ) else spec.formattingSingleMatch,  #295 (line in Coconut source)
            formattingDoubleMatch=later.formattingDoubleMatch if isJust(  #296 (line in Coconut source)
                later.formattingDoubleMatch  #297 (line in Coconut source)
            ) else spec.formattingDoubleMatch)  #298 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(joined, None, lambda: {"_coconut": lambda: _coconut, "FormattingSpec": lambda: FormattingSpec})  #291 (line in Coconut source)


    return reduce(  #301 (line in Coconut source)
        lambda found, spec: {**found, spec.formattingDelimChar: joined(found.get(spec.formattingDelimChar), spec)},  #302 (line in Coconut source)
        reversed(specs), {})  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_formats)  #288 (line in Coconut source)


def _dispatch(specs: _coconut.typing.Sequence[InlineParserSpec]) -> (_coconut.typing.Tuple[_coconut.typing.Callable[[TokType], InlineParser[T.Any]], T.Container[TokType]]):  #308 (line in Coconut source)
    """The parsers to try at each kind of token, and the kinds that have any."""  #309 (line in Coconut source)
    kinds = {kind for spec in specs for kind in maybe((), ident, spec.inlineParserStartsWith)}  #310 (line in Coconut source)
    always = choice([spec.inlineParserParser for spec in specs if not isJust(spec.inlineParserStartsWith)])  #311 (line in Coconut source)
    table = {  #312 (line in Coconut source)
        kind: choice(  #313 (line in Coconut source)
            [spec.inlineParserParser for spec in specs if maybe(True, (_coconut_partial(_coconut_in, kind)), spec.inlineParserStartsWith)])  #314 (line in Coconut source)
        for kind in kinds}  #316 (line in Coconut source)
    return (lambda kind: table.get(kind, always), frozenset(kinds) if always is parserZero else _Everything())  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dispatch)  #308 (line in Coconut source)


class _Everything():  #321 (line in Coconut source)
    def __contains__(self, _: T.Any) -> bool:  #322 (line in Coconut source)
        return True  #322 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #322 (line in Coconut source)

def _plain_kinds(specs: _coconut.typing.Sequence[InlineParserSpec]) -> _coconut.typing.Callable[[TokType], bool]:  #325 (line in Coconut source)
    """Whether tokens of a kind are only text, for parsers with CommonMark's own."""  #326 (line in Coconut source)
    others = [spec for spec in specs if spec is not defaultInlineParserSpec]  #327 (line in Coconut source)
    special = {Symbol(c) for c in "\\`&<"}.union(*(maybe((), ident, spec.inlineParserStartsWith) for spec in others))  #328 (line in Coconut source)
    ours = len(others) < len(specs) and all((isJust(spec.inlineParserStartsWith) for spec in others))  #329 (line in Coconut source)
    return lambda kind: ours and kind not in special  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain_kinds)  #325 (line in Coconut source)


def _preceding_types(delimiters: frozenset[str], toks: T.List[Tok]) -> T.Dict[SourcePos, TokType]:  #333 (line in Coconut source)
# (what's before each delimiter, and before each word that comes after a symbol)
    return {  #335 (line in Coconut source)
        tok.tokPos: before for tok, before in zip(toks, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [LineEnd(),], lambda: map(((lambda _coconut_obj: _coconut_obj.tokType) if TYPE_CHECKING else _coconut.operator.attrgetter("tokType")), toks)))))  #336 (line in Coconut source)
        if tok.tokContents in delimiters or (isinstance)(tok.tokType, WordChars) and (isinstance)(before, Symbol)}  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_preceding_types)  #333 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def _backticks(toks: T.List[Tok]) -> frozendict[int, T.Tuple[SourcePos, ...]]:  #341 (line in Coconut source)
    """Where there are this many backticks in a row, for each number of them."""  #342 (line in Coconut source)
    starts = [  #343 (line in Coconut source)
        i for i, tok in enumerate(toks)  #344 (line in Coconut source)
        if tok.tokContents == "`" and (i == 0 or toks[i - 1].tokContents != "`")]  #345 (line in Coconut source)
    found = collectby(_coconut_partial(_run_length, "`", toks), starts, value_func=lambda i: toks[i].tokPos)  #347 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(((n, tuple(positions)) for n, positions in found.items()))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_backticks)  #341 (line in Coconut source)


def _run_length(c: str, toks: _coconut.typing.Sequence[Tok], start: int) -> int:  #351 (line in Coconut source)
    """How many of this character there are in a row."""  #352 (line in Coconut source)
    return next((i for i in range(start, len(toks)) if toks[i].tokContents != c), len(toks)) - start  #353 (line in Coconut source)


# Parsing chunks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_length)  #351 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def _chunk(  #359 (line in Coconut source)
    formats: T.Dict[str, FormattingSpec],  #360 (line in Coconut source)
    delimiters: frozenset[str],  #361 (line in Coconut source)
    specs: _coconut.typing.Sequence[InlineParserSpec],  #362 (line in Coconut source)
    attributes: InlineParser[Attributes],  #363 (line in Coconut source)
    ) -> InlineParser[Chunk]:  #364 (line in Coconut source)
    parsers, kinds = _dispatch(specs)  #365 (line in Coconut source)
    delimiter = _coconut_partial(_delimiter, formats, delimiters)  #366 (line in Coconut source)
    either_ = attributes.__fmap__(AddAttributes).__alt__(  #367 (line in Coconut source)
        _inlines(parsers, delimiters, _plain_kinds(specs)).__fmap__(Parsed))  #368 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #370 (line in Coconut source)
        if TYPE_CHECKING:  #370 (line in Coconut source)
            pos = _coconut.typing.cast(_coconut.typing.Any, None)  #370 (line in Coconut source)
        else:  #370 (line in Coconut source)
            try: pos = _coconut_lambda_locals_0['pos'] if 'pos' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #370 (line in Coconut source)
            except _coconut.NameError: pass  #370 (line in Coconut source)
        if TYPE_CHECKING:  #370 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Chunk(found, pos, toks)) for [found, toks] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #370 (line in Coconut source)
        else:  #370 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #370 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #370 (line in Coconut source)
                _coconut_match_check_0 = False  #370 (line in Coconut source)
                if TYPE_CHECKING:  #370 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_sentinel  #370 (line in Coconut source)
                    _coconut_match_set_name_toks = _coconut_sentinel  #370 (line in Coconut source)
                    found = _coconut_sentinel  #370 (line in Coconut source)
                    toks = _coconut_sentinel  #370 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #370 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #370 (line in Coconut source)
                if _coconut_match_args_len == 1:  #370 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #370 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #370 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_2[0]  #370 (line in Coconut source)
                        _coconut_match_set_name_toks = _coconut_match_temp_2[1]  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_0 = True  #370 (line in Coconut source)
                if _coconut_match_check_0:  #370 (line in Coconut source)
                    found = _coconut_match_set_name_found  #370 (line in Coconut source)
                    toks = _coconut_match_set_name_toks  #370 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #370 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'parsed = getPosition.__bind__(pos => withRaw(either_).__fmap__(def ((found, toks)) => Chunk(found, pos, toks)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #370 (line in Coconut source)
                if _coconut_match_check_0 is False:  #370 (line in Coconut source)
                    raise _coconut_FunctionMatchError('parsed = getPosition.__bind__(pos => withRaw(either_).__fmap__(def ((found, toks)) => Chunk(found, pos, toks)))', _coconut_match_args, _coconut_match_kwargs)  #370 (line in Coconut source)
                return Chunk(found, pos, toks)  #370 (line in Coconut source)

        return _coconut_lambda_0  #370 (line in Coconut source)
    parsed = getPosition.__bind__(lambda pos: withRaw(either_).__fmap__(((lambda _coconut_lambda_arg_0: ([(Chunk(found, pos, toks)) for [found, toks] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: pos, ))))))  #370 (line in Coconut source)

    @_coconut_tco  #372 (line in Coconut source)
    def quick(st: _State, idx: int) -> _coconut.typing.Union[_Ok, _Error]:  #372 (line in Coconut source)
        """A delimiter that nothing else can start with."""  #373 (line in Coconut source)
        at = idx - st.base  #374 (line in Coconut source)
        here = at < len(st.inp) and st.inp[at].tokType not in kinds  #375 (line in Coconut source)
        if here:  #376 (line in Coconut source)
            return _coconut_tail_call_of(delimiter)(st, idx)  #376 (line in Coconut source)
        return _coconut_tail_call_of(_failed)(st, idx)  #376 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(quick, None, lambda: {"_State": lambda: _State, "int": lambda: int, "_coconut": lambda: _coconut, "_Ok": lambda: _Ok, "_Error": lambda: _Error})  #372 (line in Coconut source)


    return _coconut_tail_call_of(choice)([_Prim(quick), parsed, _Prim(delimiter)])  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk)  #359 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def _delimiter(  #381 (line in Coconut source)
    formats: T.Dict[str, FormattingSpec], delimiters: frozenset[str], st: _State, idx: int  #382 (line in Coconut source)
    ) -> _coconut.typing.Union[_Ok, _Error]:  #383 (line in Coconut source)
    start = idx - st.base  #384 (line in Coconut source)
    if start >= len(st.inp) or st.inp[start].tokContents not in delimiters:  #385 (line in Coconut source)
        return _coconut_tail_call_of(_failed)(st, idx)  #386 (line in Coconut source)
    tok = st.inp[start]  #387 (line in Coconut source)
    c = tok.tokContents  #388 (line in Coconut source)
    spec = formats.get(c)  #389 (line in Coconut source)
    end = start + (1 if spec is None else _run_length(c, st.inp, start))  #390 (line in Coconut source)
    after: TokType = st.inp[end].tokType if end < len(st.inp) else LineEnd()  #391 (line in Coconut source)
    before = st.user.precedingTokTypes.get(tok.tokPos)  #392 (line in Coconut source)
    symbols_matter = spec is None or not spec.formattingIgnorePunctuation  #393 (line in Coconut source)
    white_before = (isinstance)(before, (Spaces, UnicodeSpace, LineEnd))  #394 (line in Coconut source)
    white_after = (isinstance)(after, (Spaces, UnicodeSpace, LineEnd))  #395 (line in Coconut source)
    symbol_before = symbols_matter and (isinstance)(before, Symbol)  #396 (line in Coconut source)
    symbol_after = symbols_matter and (isinstance)(after, Symbol)  #397 (line in Coconut source)
    left = not white_after and (not symbol_after or white_before or symbol_before)  #398 (line in Coconut source)
    right = not white_before and (not symbol_before or white_after or symbol_after)  #399 (line in Coconut source)
    anywhere = spec is None or spec.formattingIntraWord  #400 (line in Coconut source)
    kind = Delim(  #401 (line in Coconut source)
        c,  #402 (line in Coconut source)
        left and (anywhere or not right or symbol_before),  #403 (line in Coconut source)
        right and (anywhere or not left or symbol_after),  #404 (line in Coconut source)
        end - start,  #405 (line in Coconut source)
        spec)  #406 (line in Coconut source)
    return _coconut_tail_call_of(_moved)(Chunk(kind, tok.tokPos, st.inp[start:end]), st, idx, end + st.base)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delimiter)  #381 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #411 (line in Coconut source)

@do  #411 (line in Coconut source)
async def withAttributes(p: InlineParser[_coconut_typevar_A_1]) -> InlineParser[_coconut_typevar_A_1]:  #412 (line in Coconut source)
    """
    withAttributes :: (IsInline a, Monad m) => InlineParser m a -> InlineParser m a
    -- p, with any attributes that come after it
    """  #416 (line in Coconut source)
    x = await p  #417 (line in Coconut source)
    st = await getState  #418 (line in Coconut source)
    return option(x, st.attributeParser.__fmap__(lambda attributes: addAttributes(attributes, x)))  #419 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAttributes)  #411 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def _inlines(  #422 (line in Coconut source)
    parsers: _coconut.typing.Callable[[TokType], InlineParser[T.Any]], delimiters: frozenset[str], is_plain: _coconut.typing.Callable[[TokType], bool]  #423 (line in Coconut source)
    ) -> InlineParser[T.Any]:  #424 (line in Coconut source)
    """One or more inlines, up to a delimiter."""  #425 (line in Coconut source)

    @do  #427 (line in Coconut source)
    async def parsed() -> InlineParser[T.Any]:  #428 (line in Coconut source)
        tok = await lookAhead(anyTok)  #429 (line in Coconut source)
        x, toks = await withRaw(parsers(tok.tokType))  #430 (line in Coconut source)
        end = await getPosition  #431 (line in Coconut source)
        output = await getOutput  #432 (line in Coconut source)
        return pure(ranged(output, _range(toks, end), x))  #433 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed, None, lambda: {"InlineParser": lambda: InlineParser, "T": lambda: T})  #427 (line in Coconut source)


    @do  #435 (line in Coconut source)
    async def fallback() -> InlineParser[T.Any]:  #436 (line in Coconut source)
        tok = await satisfyTok(lambda tok: tok.tokContents not in delimiters)  #437 (line in Coconut source)
        end = await getPosition  #438 (line in Coconut source)
        output = await getOutput  #439 (line in Coconut source)
        return pure(ranged(output, SourceRange(((tok.tokPos, end),)), str_(output, tok.tokContents)))  #440 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fallback, None, lambda: {"InlineParser": lambda: InlineParser, "T": lambda: T})  #435 (line in Coconut source)


    return _coconut_tail_call_of(many1(_Prim(_coconut_partial(_plain_run, delimiters, is_plain)).__alt__(withAttributes(parsed().__alt__(fallback())))).__bind__)(  #442 (line in Coconut source)
        lambda found: getOutput.__fmap__(lambda output: _joined(output, found)))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inlines)  #422 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def _plain_run(delimiters: frozenset[str], is_plain: _coconut.typing.Callable[[TokType], bool], st: _State, idx: int) -> _coconut.typing.Union[_Ok, _Error]:  #447 (line in Coconut source)
    """The tokens from here that are only text, which most are, in one step."""  #448 (line in Coconut source)
    toks = st.inp  #449 (line in Coconut source)
    start = idx - st.base  #450 (line in Coconut source)

    def goes_on(at: int) -> bool:  #452 (line in Coconut source)
        tok = toks[at]  #453 (line in Coconut source)
        after = toks[at + 1] if at + 1 < len(toks) else None  #454 (line in Coconut source)
        return (  #455 (line in Coconut source)
            tok.tokContents not in delimiters  #456 (line in Coconut source)
            and is_plain(tok.tokType)  #457 (line in Coconut source)
            and not ((isinstance)(tok.tokType, Spaces) and after is not None and (isinstance)(after.tokType, LineEnd))  #459 (line in Coconut source)
            and (after is None or after.tokContents != "{"))  #461 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(goes_on, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #452 (line in Coconut source)


    end = next((at for at in range(start, len(toks)) if not goes_on(at)), len(toks))  #464 (line in Coconut source)
    if end == start:  #465 (line in Coconut source)
        return _coconut_tail_call_of(_failed)(st, idx)  #466 (line in Coconut source)
    output = st.user.ipOutput  #467 (line in Coconut source)
    done = _moved(None, st, idx, end + st.base)  #468 (line in Coconut source)
    if not (defines)(output, "__ranged__"):  #469 (line in Coconut source)
        return _coconut_tail_call_of(done._replace)(value=_joined(output, map(_coconut_partial(_plain, output), toks[start:end])))  #470 (line in Coconut source)
    ends = _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [tok.tokPos for tok in toks[start + 1:end]], lambda: [done.state.pos,])))  #471 (line in Coconut source)
    return _coconut_tail_call_of(done._replace)(value=_joined(output, (  #472 (line in Coconut source)
        ranged(output, _range([tok,], pos), _plain(output, tok)) for tok, pos in zip(toks[start:end], ends))))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain_run)  #447 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def _plain(output: T.Any, tok: Tok) -> T.Any:  #477 (line in Coconut source)
    if (isinstance)(tok.tokType, LineEnd):  #478 (line in Coconut source)
        return _coconut_tail_call_of(softBreak)(output)  #478 (line in Coconut source)
    return _coconut_tail_call_of(str_)(output, tok.tokContents)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #477 (line in Coconut source)


def _joined(output: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #481 (line in Coconut source)
    return reduce(mappend, xs, noContent(output))  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #481 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def _range(toks: T.List[Tok], end: SourcePos) -> SourceRange:  #484 (line in Coconut source)
    """The parts of lines that toks, which go up to end, are on."""  #485 (line in Coconut source)
    if not toks:  #486 (line in Coconut source)
        return _coconut_tail_call_of(SourceRange)(())  #486 (line in Coconut source)
    if toks[0].tokPos.sourceLine == end.sourceLine:  #486 (line in Coconut source)
        return _coconut_tail_call_of(SourceRange)(((toks[0].tokPos, end),))  #486 (line in Coconut source)
    return _coconut_tail_call_of(SourceRange)(tuple(_line_ranges(toks, end)))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_range)  #484 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def _line_ranges(toks: T.List[Tok], end: SourcePos) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[SourcePos, SourcePos])]:  #491 (line in Coconut source)
    while True:  #491 (line in Coconut source)
        n = next((i for i, tok in enumerate(toks) if (isinstance)(tok.tokType, LineEnd)), len(toks))  #492 (line in Coconut source)
        if n == len(toks):  #493 (line in Coconut source)
            return [(toks[0].tokPos, end),] if toks else []  #494 (line in Coconut source)
        if n == 0:  #495 (line in Coconut source)
            try:  #496 (line in Coconut source)
                _coconut_tre_check_0 = _line_ranges is _coconut_recursive_func_1  #496 (line in Coconut source)
            except _coconut.NameError:  #496 (line in Coconut source)
                _coconut_tre_check_0 = False  #496 (line in Coconut source)
            if _coconut_tre_check_0:  #496 (line in Coconut source)
                (toks, end,) = (toks[1:], end,)  #496 (line in Coconut source)
                continue  #496 (line in Coconut source)
            else:  #496 (line in Coconut source)
                return _coconut_tail_call_of(_line_ranges)(toks[1:], end)  #496 (line in Coconut source)

# (lines that go on at the first column are one part)
        if n + 1 < len(toks) and toks[n + 1].tokPos.sourceColumn == 1:  #498 (line in Coconut source)
            try:  #499 (line in Coconut source)
                _coconut_tre_check_0 = _line_ranges is _coconut_recursive_func_1  #499 (line in Coconut source)
            except _coconut.NameError:  #499 (line in Coconut source)
                _coconut_tre_check_0 = False  #499 (line in Coconut source)
            if _coconut_tre_check_0:  #499 (line in Coconut source)
                (toks, end,) = ([toks[0], *toks[n + 1:]], end,)  #499 (line in Coconut source)
                continue  #499 (line in Coconut source)
            else:  #499 (line in Coconut source)
                return _coconut_tail_call_of(_line_ranges)([toks[0], *toks[n + 1:]], end)  #499 (line in Coconut source)

        return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [(toks[0].tokPos, toks[n].tokPos),], lambda: _line_ranges(toks[n + 1:], end))))  #500 (line in Coconut source)
        return None  #491 (line in Coconut source)





_coconut_recursive_func_1 = _line_ranges  #491 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_ranges)  #491 (line in Coconut source)


@do  #506 (line in Coconut source)
async def _break(output: T.Any, tok: Tok) -> InlineParser[T.Any]:  #507 (line in Coconut source)
    if len(tok.tokContents) >= 2:  #508 (line in Coconut source)
        await lineEnd  #509 (line in Coconut source)
        return pure(lineBreak(output))  #510 (line in Coconut source)
    await lookAhead(lineEnd)  #511 (line in Coconut source)
    return pure(noContent(output))  #512 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_break)  #506 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def _is_escapable(tok: Tok) -> bool:  #515 (line in Coconut source)
    if TYPE_CHECKING:  #516 (line in Coconut source)
        return (isinstance)(tok.tokType, LineEnd) or _is_ascii_symbol(tok)  #516 (line in Coconut source)
    else:  #516 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(tok.tokType, LineEnd)  #516 (line in Coconut source)
        if _coconut_tail_operand_0:  #516 (line in Coconut source)
            return _coconut_tail_operand_0  #516 (line in Coconut source)
        return _coconut_tail_call_of(_is_ascii_symbol)(tok)  #516 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_escapable)  #515 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def _is_ascii_symbol(tok: Tok) -> bool:  #519 (line in Coconut source)
    if TYPE_CHECKING:  #519 (line in Coconut source)
        return (isinstance)(tok.tokType, Symbol) and tok.tokContents.isascii()  #519 (line in Coconut source)
    else:  #519 (line in Coconut source)
        _coconut_tail_operand_1 = (isinstance)(tok.tokType, Symbol)  #519 (line in Coconut source)
        if not _coconut_tail_operand_1:  #519 (line in Coconut source)
            return _coconut_tail_operand_1  #519 (line in Coconut source)
        return _coconut_tail_call_of(tok.tokContents.isascii)()  #519 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_ascii_symbol)  #519 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def _escape(output: T.Any) -> InlineParser[T.Any]:  #522 (line in Coconut source)
    return _coconut_tail_call_of(satisfyTok(_is_escapable).__fmap__)(lambda tok: (  #523 (line in Coconut source)
        lineBreak(output) if (isinstance)(tok.tokType, LineEnd) else escapedChar(output, tok.tokContents)))  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escape)  #522 (line in Coconut source)


@do  #528 (line in Coconut source)
async def _autolink(output: T.Any) -> InlineParser[T.Any]:  #529 (line in Coconut source)
    target, shown = await _uri.__alt__(_email)  #530 (line in Coconut source)
    await symbol(">")  #531 (line in Coconut source)
    return pure(link(target, "", str_(output, shown)))  #532 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_autolink)  #528 (line in Coconut source)


@do  #535 (line in Coconut source)
async def _html_inline(output: T.Any, tok: Tok) -> InlineParser[T.Any]:  #536 (line in Coconut source)
    st = await getState  #537 (line in Coconut source)
    toks = await htmlTag(st.ipEnders)  #538 (line in Coconut source)
    return pure(rawInline(output, Format("html"), untokenize([tok, *toks])))  #539 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_inline)  #535 (line in Coconut source)


if TYPE_CHECKING:  #542 (line in Coconut source)
    @_coconut_tco  #542 (line in Coconut source)
    def _default_at(output: T.Any, tok: Tok) -> InlineParser[T.Any]:  #542 (line in Coconut source)
        """What a token starts, when that can be something other than itself."""  #542 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #542 (line in Coconut source)
else:  #542 (line in Coconut source)
    @_coconut_tco  #542 (line in Coconut source)
    @_coconut_match_params('0 output, tok', {"output": 'T.Any', "tok": 'Tok', "return": 'InlineParser[T.Any]'})  #543 (line in Coconut source)
    def _default_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #542 (line in Coconut source)
        """What a token starts, when that can be something other than itself."""  #542 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #542 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #542 (line in Coconut source)

        if TYPE_CHECKING:  #542 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #542 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #542 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #542 (line in Coconut source)
        if not _coconut_match_check_1:  #545 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #545 (line in Coconut source)
            if TYPE_CHECKING:  #545 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_sentinel  #545 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #545 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #545 (line in Coconut source)
                output = _coconut_sentinel  #545 (line in Coconut source)
                tok = _coconut_sentinel  #545 (line in Coconut source)
                text = _coconut_sentinel  #545 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("output" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #545 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("output")  #545 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #545 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Tok):  #545 (line in Coconut source)
                    _coconut_match_set_name_output = _coconut_match_temp_3  #545 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_4  #545 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #545 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #545 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #545 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_5[2]  #545 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Spaces):  #545 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Spaces, 'Spaces', 0)  # type: _coconut_matched_fields  #545 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #545 (line in Coconut source)
                                if not _coconut_match_kwargs:  #545 (line in Coconut source)
                                    _coconut_match_check_1 = True  #545 (line in Coconut source)
            if _coconut_match_check_1:  #545 (line in Coconut source)
                output = _coconut_match_set_name_output  #545 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #545 (line in Coconut source)
                text = _coconut_match_set_name_text  #545 (line in Coconut source)

                return _coconut_tail_call_of(option)(str_(output, text), _break(output, tok))  #545 (line in Coconut source)

        if not _coconut_match_check_1:  #546 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #546 (line in Coconut source)
            if TYPE_CHECKING:  #546 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #546 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_sentinel  #546 (line in Coconut source)
                output = _coconut_sentinel  #546 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("output" not in _coconut_match_kwargs):  #546 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_match_args[0]  #546 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #546 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Tok):  #546 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #546 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_9[2] == "\\"):  #546 (line in Coconut source)
                        if not _coconut_match_kwargs:  #546 (line in Coconut source)
                            _coconut_match_check_1 = True  #546 (line in Coconut source)
            if _coconut_match_check_1:  #546 (line in Coconut source)
                output = _coconut_match_set_name_output  #546 (line in Coconut source)

                return _coconut_tail_call_of(option)(str_(output, "\\"), _escape(output))  #546 (line in Coconut source)

        if not _coconut_match_check_1:  #547 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #547 (line in Coconut source)
            if TYPE_CHECKING:  #547 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #547 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_sentinel  #547 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #547 (line in Coconut source)
                output = _coconut_sentinel  #547 (line in Coconut source)
                tok = _coconut_sentinel  #547 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("output" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #547 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("output")  #547 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #547 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Tok):  #547 (line in Coconut source)
                    _coconut_match_set_name_output = _coconut_match_temp_10  #547 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_11  #547 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #547 (line in Coconut source)
                    if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_12[2] == "`"):  #547 (line in Coconut source)
                        if not _coconut_match_kwargs:  #547 (line in Coconut source)
                            _coconut_match_check_1 = True  #547 (line in Coconut source)
            if _coconut_match_check_1:  #547 (line in Coconut source)
                output = _coconut_match_set_name_output  #547 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #547 (line in Coconut source)

                return _coconut_tail_call_of(pBacktickSpan(tok).__fmap__)(_coconut_lambda_partial(either,  #548 (line in Coconut source)
                    lambda toks: str_(output, untokenize(toks)), lambda toks: code(output, normalizeCodeSpan(untokenize(toks)))))  #549 (line in Coconut source)

        if not _coconut_match_check_1:  #551 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #551 (line in Coconut source)
            if TYPE_CHECKING:  #551 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #551 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_sentinel  #551 (line in Coconut source)
                output = _coconut_sentinel  #551 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("output" not in _coconut_match_kwargs):  #551 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_match_args[0]  #551 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #551 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Tok):  #551 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #551 (line in Coconut source)
                    if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_14[2] == "&"):  #551 (line in Coconut source)
                        if not _coconut_match_kwargs:  #551 (line in Coconut source)
                            _coconut_match_check_1 = True  #551 (line in Coconut source)
            if _coconut_match_check_1:  #551 (line in Coconut source)
                output = _coconut_match_set_name_output  #551 (line in Coconut source)

                return _coconut_tail_call_of(option)(  #552 (line in Coconut source)
                    str_(output, "&"), numEntity.__alt__(charEntity).__fmap__(lambda toks: entity(output, "&" + untokenize(toks))))  #553 (line in Coconut source)

        if not _coconut_match_check_1:  #555 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #555 (line in Coconut source)
            if TYPE_CHECKING:  #555 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #555 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_sentinel  #555 (line in Coconut source)
                _coconut_match_set_name_tok = _coconut_sentinel  #555 (line in Coconut source)
                output = _coconut_sentinel  #555 (line in Coconut source)
                tok = _coconut_sentinel  #555 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("output" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #555 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("output")  #555 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #555 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Tok):  #555 (line in Coconut source)
                    _coconut_match_set_name_output = _coconut_match_temp_15  #555 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_16  #555 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #555 (line in Coconut source)
                    if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_17[2] == "<"):  #555 (line in Coconut source)
                        if not _coconut_match_kwargs:  #555 (line in Coconut source)
                            _coconut_match_check_1 = True  #555 (line in Coconut source)
            if _coconut_match_check_1:  #555 (line in Coconut source)
                output = _coconut_match_set_name_output  #555 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #555 (line in Coconut source)

                return _coconut_tail_call_of(option)(str_(output, "<"), try_(_autolink(output)).__alt__(_html_inline(output, tok)))  #556 (line in Coconut source)

        if not _coconut_match_check_1:  #557 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #557 (line in Coconut source)
            if TYPE_CHECKING:  #557 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #557 (line in Coconut source)
            if _coconut_match_args_len == 2:  #557 (line in Coconut source)
                if not _coconut_match_kwargs:  #557 (line in Coconut source)
                    _coconut_match_check_1 = True  #557 (line in Coconut source)
            if _coconut_match_check_1:  #557 (line in Coconut source)

                return parserZero  #557 (line in Coconut source)



        if _coconut_match_check_1 is False:  #542 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _default_at:', _coconut_match_args, _coconut_match_kwargs)  #542 (line in Coconut source)




@do  #560 (line in Coconut source)
async def _default_parser() -> InlineParser[T.Any]:  #561 (line in Coconut source)
    tok = await anyTok  #562 (line in Coconut source)
    st = await getState  #563 (line in Coconut source)
    if (isinstance)(tok.tokType, (WordChars, UnicodeSpace)):  #564 (line in Coconut source)
        return pure(str_(st.ipOutput, tok.tokContents))  #565 (line in Coconut source)
    if (isinstance)(tok.tokType, LineEnd):  #566 (line in Coconut source)
        return pure(softBreak(st.ipOutput))  #567 (line in Coconut source)
    return _default_at(st.ipOutput, tok)  #568 (line in Coconut source)


#: defaultInlineParser :: (Monad m, IsInline a) => InlineParser m a

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default_parser)  #560 (line in Coconut source)


defaultInlineParser: InlineParser[T.Any] = try_(_default_parser())  #572 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #572 (line in Coconut source)

#: defaultInlineParserSpec :: (Monad m, IsInline a) => InlineParserSpec m a
defaultInlineParserSpec: InlineParserSpec = startsWith(  #575 (line in Coconut source)
    [WordChars(), LineEnd(), Spaces(), UnicodeSpace(), Symbol("\\"), Symbol("`"), Symbol("&"), Symbol("<")],  #576 (line in Coconut source)
    defaultInlineParser)  #577 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #575 (line in Coconut source)


@do  #581 (line in Coconut source)
async def pBacktickSpan(tok: Tok) -> InlineParser[Either[T.List[Tok], T.List[Tok]]]:  #582 (line in Coconut source)
    """
    pBacktickSpan :: Monad m => Tok -> InlineParser m (Either [Tok] [Tok])
    -- after a first backtick (tok): the code up to as many of them, or Left
    --  the backticks themselves if there's nothing that they match
    """  #587 (line in Coconut source)
    toks = [tok, *await symbols("`")]  #588 (line in Coconut source)
    n = len(toks)  #589 (line in Coconut source)
    st = await getState  #590 (line in Coconut source)
    ends = tuple(dropwhile(_coconut_complex_partial(posLE, {1: tok.tokPos}, 2, ()), st.backtickSpans.get(n, ())))  #591 (line in Coconut source)
    await updateState(lambda st: st._replace(backtickSpans=st.backtickSpans | {n: ends[1:]}))  #592 (line in Coconut source)
    if not ends:  #593 (line in Coconut source)
        return pure(Left(toks))  #594 (line in Coconut source)
    inside = await takeWhileTok(lambda tok: posLT(tok.tokPos, ends[0]))  #595 (line in Coconut source)
    await symbols("`")  #596 (line in Coconut source)
    return pure(Right(inside))  #597 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(pBacktickSpan)  #581 (line in Coconut source)


def normalizeCodeSpan(text: str) -> str:  #600 (line in Coconut source)
    """
    normalizeCodeSpan :: Text -> Text
    -- line endings are spaces, and a space on both sides goes away
    """  #604 (line in Coconut source)
    _coconut_where_spaced_0 = text.replace("\n", " ")  #606 (line in Coconut source)


    return _coconut_where_spaced_0[1:-1] if _coconut_where_spaced_0.strip(" ") and _coconut_where_spaced_0[0] == _coconut_where_spaced_0[-1] == " " else _coconut_where_spaced_0  #605 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizeCodeSpan)  #600 (line in Coconut source)


def _is_in_uri(tok: Tok) -> bool:  #609 (line in Coconut source)
    _coconut_case_match_to_2 = tok.tokType  #609 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #610 (line in Coconut source)
    if TYPE_CHECKING:  #610 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #610 (line in Coconut source)
    _coconut_case_match_check_2 = True  #610 (line in Coconut source)
    if _coconut_case_match_check_2:  #610 (line in Coconut source)
        _coconut_case_match_check_2 = False  #610 (line in Coconut source)
        if not _coconut_case_match_check_2:  #610 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Spaces):  #610 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_2, Spaces, 'Spaces', 0)  # type: _coconut_matched_fields  #610 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #610 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #610 (line in Coconut source)

        if not _coconut_case_match_check_2:  #610 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, LineEnd):  #610 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_2, LineEnd, 'LineEnd', 0)  # type: _coconut_matched_fields  #610 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #610 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #610 (line in Coconut source)


    if _coconut_case_match_check_2 is True:  #610 (line in Coconut source)
        return False  #610 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #611 (line in Coconut source)
        if TYPE_CHECKING:  #611 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #611 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #611 (line in Coconut source)
            c = _coconut_sentinel  #611 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Symbol):  #611 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_2, Symbol, 'Symbol', 1)  # type: _coconut_matched_fields  #611 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #611 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_20[0]  #611 (line in Coconut source)
                _coconut_case_match_check_2 = True  #611 (line in Coconut source)
        if _coconut_case_match_check_2:  #611 (line in Coconut source)
            c = _coconut_match_set_name_c  #611 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #611 (line in Coconut source)
            return c > " " and c not in "<>"  #611 (line in Coconut source)
    return True  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_in_uri)  #609 (line in Coconut source)


@lazy  #615 (line in Coconut source)
@do  #616 (line in Coconut source)
async def _uri_() -> InlineParser[(_coconut.typing.Tuple[str, str])]:  #617 (line in Coconut source)
    first = await satisfyWord(lambda word: word.isascii() and word[0].isalpha())  #618 (line in Coconut source)
    rest = await takeWhileTok(lambda tok: (isinstance)(tok.tokType, WordChars) or tok.tokContents in ("+", ".", "-"))  #619 (line in Coconut source)
    scheme = untokenize([first, *rest])  #620 (line in Coconut source)
    await guard_(2 <= len(scheme) <= 32)  #621 (line in Coconut source)
    await symbol(":")  #622 (line in Coconut source)
    uri = scheme + ":" + untokenize(await takeWhileTok(_is_in_uri))  #623 (line in Coconut source)
    return pure((uri, uri))  #624 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uri_)  #615 (line in Coconut source)


_uri: InlineParser[(_coconut.typing.Tuple[str, str])] = try_(_uri_)  #627 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #627 (line in Coconut source)

_email_symbols = frozenset(".!#$%&'*+/=?^_`{|}~-]")  #629 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def _is_in_email(tok: Tok) -> bool:  #632 (line in Coconut source)
    if TYPE_CHECKING:  #633 (line in Coconut source)
        return tok.tokContents in _email_symbols or (isinstance)(tok.tokType, WordChars) and tok.tokContents.isascii()  #633 (line in Coconut source)
    else:  #633 (line in Coconut source)
        if tok.tokContents in _email_symbols:  #633 (line in Coconut source)
            return True  #633 (line in Coconut source)
        _coconut_tail_operand_2 = (isinstance)(tok.tokType, WordChars)  #633 (line in Coconut source)
        if not _coconut_tail_operand_2:  #633 (line in Coconut source)
            return _coconut_tail_operand_2  #633 (line in Coconut source)
        return _coconut_tail_call_of(tok.tokContents.isascii)()  #633 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_in_email)  #632 (line in Coconut source)


@lazy  #636 (line in Coconut source)
@do  #637 (line in Coconut source)
async def _domain_part() -> InlineParser[str]:  #638 (line in Coconut source)
    first = await satisfyWord(str.isascii)  #639 (line in Coconut source)
    hyphen = symbol("-").__bind__(lambda tok: lookAhead(satisfyTok(lambda tok: tok.tokContents != ".")).__fmap__(const(tok)))  #640 (line in Coconut source)
    rest = await many(hyphen.__alt__(satisfyWord(str.isascii)))  #641 (line in Coconut source)
    return pure(untokenize([first, *rest]))  #642 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_domain_part)  #636 (line in Coconut source)


@lazy  #645 (line in Coconut source)
@do  #646 (line in Coconut source)
async def _email() -> InlineParser[(_coconut.typing.Tuple[str, str])]:  #647 (line in Coconut source)
    name = await takeWhileTok(_is_in_email)  #648 (line in Coconut source)
    await guard_(name)  #649 (line in Coconut source)
    await symbol("@")  #650 (line in Coconut source)
    parts = [await _domain_part, *await many(symbol(".").__bind__(lambda _: _domain_part))]  #651 (line in Coconut source)
    address = untokenize(name) + "@" + ".".join(parts)  #652 (line in Coconut source)
    return pure(("mailto:" + address, address))  #653 (line in Coconut source)


# Lists with a place in them. The lists on both sides are linked lists of
#  (first, rest) pairs, so that moving takes constant time:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_email)  #645 (line in Coconut source)


class Cursor(_coconut.typing.NamedTuple("Cursor", [("center", '_coconut.typing.Optional[Chunk]'), ("befores", 'T.Any'), ("afters", 'T.Any')])):  #660 (line in Coconut source)
    __slots__ = ()  #660 (line in Coconut source)
    _coconut_is_data = True  #660 (line in Coconut source)
    __match_args__ = ('center', 'befores', 'afters')  #660 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #660 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #660 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #660 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #660 (line in Coconut source)
    def __eq__(self, other):  #660 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #660 (line in Coconut source)
    def __hash__(self):  #660 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #660 (line in Coconut source)
    if not TYPE_CHECKING:  #660 (line in Coconut source)
        center: _coconut.typing.Optional[Chunk]  #660 (line in Coconut source)
        befores: T.Any  #660 (line in Coconut source)
        afters: T.Any  #660 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #660 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #660 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #660 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #660 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #660 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (center, befores, afters,) = _coconut.data_field_getters(3)  #660 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #660 (line in Coconut source)

    def left(self) -> Cursor:  #661 (line in Coconut source)
        _coconut_where_after_0 = self.afters if self.center is None else (self.center, self.afters)  #663 (line in Coconut source)

        return Cursor(None, (), _coconut_where_after_0) if not self.befores else Cursor(self.befores[0], self.befores[1], _coconut_where_after_0)  #662 (line in Coconut source)


    def right(self) -> Cursor:  #665 (line in Coconut source)
        _coconut_where_before_0 = self.befores if self.center is None else (self.center, self.befores)  #667 (line in Coconut source)


        return Cursor(None, _coconut_where_before_0, ()) if not self.afters else Cursor(self.afters[0], _coconut_where_before_0, self.afters[1])  #666 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('center', 'befores', 'afters'))  #665 (line in Coconut source)

def _items(linked: T.Any) -> Chunks:  #666 (line in Coconut source)
    return [*unfold(lambda rest: rest or None, linked),]  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #670 (line in Coconut source)


def _linked(chunks: _coconut.typing.Iterable[Chunk], rest: T.Any=()) -> T.Any:  #673 (line in Coconut source)
    return reduce(lambda done, chunk: (chunk, done), reversed(list(chunks)), rest)  #674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_linked)  #673 (line in Coconut source)


def _skip_to(pos: SourcePos, chunks: T.Any) -> T.Any:  #677 (line in Coconut source)
    """The chunks from the first that isn't before pos."""  #678 (line in Coconut source)
    return next((rest for rest in iterate(_coconut.operator.itemgetter((1)), chunks) if not rest or not posLT(rest[0].chunkPos, pos)))  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_skip_to)  #677 (line in Coconut source)


def _up_to(pos: SourcePos, chunks: T.Any) -> Chunks:  #682 (line in Coconut source)
    """The chunks before the one at pos."""  #683 (line in Coconut source)
    return list(takewhile(lambda chunk: not posEq(chunk.chunkPos, pos), unfold(lambda rest: rest or None, chunks)))  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_up_to)  #682 (line in Coconut source)


if TYPE_CHECKING:  #687 (line in Coconut source)
    _Bottoms = _coconut.TypeAliasType("_Bottoms", 'frozendict[str, SourcePos]')  # type: _coconut.typing.TypeAlias  #687 (line in Coconut source)
else:  #687 (line in Coconut source)
    _Bottoms = _coconut_type_alias('_Bottoms', 'frozendict[str, SourcePos]', _coconut.globals())  #687 (line in Coconut source)



class DState(_coconut.typing.NamedTuple("DState", [("leftCursor", 'Cursor'), ("rightCursor", 'Cursor'), ("stackBottoms", '_Bottoms'), ("absoluteBottom", 'SourcePos'), ("middleBalance", 'int'), ("middleHasBracket", 'bool')])):  #690 (line in Coconut source)
    __slots__ = ()  #690 (line in Coconut source)
    _coconut_is_data = True  #690 (line in Coconut source)
    __match_args__ = ('leftCursor', 'rightCursor', 'stackBottoms', 'absoluteBottom', 'middleBalance', 'middleHasBracket')  #690 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #690 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #690 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #690 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #690 (line in Coconut source)
    def __eq__(self, other):  #690 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #690 (line in Coconut source)
    def __hash__(self):  #690 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #690 (line in Coconut source)
    if not TYPE_CHECKING:  #690 (line in Coconut source)
        leftCursor: Cursor  #690 (line in Coconut source)
        rightCursor: Cursor  #690 (line in Coconut source)
        stackBottoms: _Bottoms  #690 (line in Coconut source)
        absoluteBottom: SourcePos  #690 (line in Coconut source)
        middleBalance: int  #690 (line in Coconut source)
        middleHasBracket: bool  #690 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #690 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #690 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #690 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #690 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #690 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (leftCursor, rightCursor, stackBottoms, absoluteBottom, middleBalance, middleHasBracket,) = _coconut.data_field_getters(6)  #690 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #690 (line in Coconut source)
    def __new__(cls,  #690 (line in Coconut source)
        leftCursor: Cursor,  #691 (line in Coconut source)
        rightCursor: Cursor,  #692 (line in Coconut source)
        stackBottoms: _Bottoms,  #693 (line in Coconut source)
        absoluteBottom: SourcePos,  #694 (line in Coconut source)
        middleBalance: int=0,  #695 (line in Coconut source)
        middleHasBracket: bool=False):  #696 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (leftCursor, rightCursor, stackBottoms, absoluteBottom, middleBalance, middleHasBracket))  #690 (line in Coconut source)
    if not TYPE_CHECKING:  #690 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1]}  #690 (line in Coconut source)
        _field_defaults = {"middleBalance": __new__.__defaults__[0], "middleHasBracket": __new__.__defaults__[1]}  #690 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('leftCursor', 'rightCursor', 'stackBottoms', 'absoluteBottom', 'middleBalance', 'middleHasBracket'))  #690 (line in Coconut source)


def _starting(chunks: Chunks, i: int, bottoms: _Bottoms) -> DState:  #700 (line in Coconut source)
    _coconut_where_cursor_0 = Cursor(chunks[i], _linked(reversed(chunks[:i])), _linked(chunks[i + 1:]))  #702 (line in Coconut source)


    return DState(_coconut_where_cursor_0, _coconut_where_cursor_0, bottoms, chunks[i].chunkPos)  #701 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starting)  #700 (line in Coconut source)


def _finished(st: DState) -> Chunks:  #705 (line in Coconut source)
    return _items(st.rightCursor.befores)[::-1]  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #705 (line in Coconut source)


def _is_delim(c: str, chunk: _coconut.typing.Optional[Chunk]) -> bool:  #708 (line in Coconut source)
    return chunk is not None and (isinstance)(chunk.chunkType, Delim) and T.cast(Delim, chunk.chunkType).delimType == c  #709 (line in Coconut source)


# Emphasis:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_delim)  #708 (line in Coconut source)


@_coconut_tco  #715 (line in Coconut source)
def processEmphasis(output: T.Any, chunks: Chunks) -> Chunks:  #715 (line in Coconut source)
    """
    processEmphasis :: IsInline a => [Chunk a] -> [Chunk a]
    """  #718 (line in Coconut source)
    start = next((  #719 (line in Coconut source)
            i  #721 (line in Coconut source)
            for i, chunk in enumerate(chunks)  #722 (line in Coconut source)
            if (isinstance)(chunk.chunkType, Delim) and T.cast(Delim, chunk.chunkType).delimCanOpen),  #723 (line in Coconut source)
        None)  #725 (line in Coconut source)
    if start is None:  #727 (line in Coconut source)
        return chunks  #727 (line in Coconut source)
    return _coconut_tail_call_of(_process_emphasis)(output, _starting(chunks, start, frozendict()))  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(processEmphasis)  #715 (line in Coconut source)


@_coconut_tco  #730 (line in Coconut source)
def _process_emphasis(output: T.Any, st: DState) -> Chunks:  #730 (line in Coconut source)
    while True:  #730 (line in Coconut source)
        left = st.leftCursor  #731 (line in Coconut source)
        right = st.rightCursor  #732 (line in Coconut source)
        closer = right.center  #733 (line in Coconut source)
        if closer is None:  #734 (line in Coconut source)
            return _coconut_tail_call_of(_finished)(st)  #735 (line in Coconut source)
        kind = closer.chunkType  #736 (line in Coconut source)
        if not ((isinstance)(kind, Delim) and kind.delimCanClose):  #737 (line in Coconut source)
            try:  #738 (line in Coconut source)
                _coconut_tre_check_0 = _process_emphasis is _coconut_recursive_func_2  #738 (line in Coconut source)
            except _coconut.NameError:  #738 (line in Coconut source)
                _coconut_tre_check_0 = False  #738 (line in Coconut source)
            if _coconut_tre_check_0:  #738 (line in Coconut source)
                (output, st,) = (  #738 (line in Coconut source)
                    output, st._replace(leftCursor=right, rightCursor=right.right()),)  #739 (line in Coconut source)
                continue  #738 (line in Coconut source)
            else:  #738 (line in Coconut source)
                return _coconut_tail_call_of(_process_emphasis)(  #738 (line in Coconut source)
                    output, st._replace(leftCursor=right, rightCursor=right.right()))  #739 (line in Coconut source)

        n = len(closer.chunkToks)  #741 (line in Coconut source)
# (what's below this can't open what this closes)
        bottom_key = f"{kind.delimType}{int(kind.delimCanOpen)}{n % 3}"  #743 (line in Coconut source)
        opener = left.center  #744 (line in Coconut source)
        if opener is not None and kind.delimSpec is not None and delimsMatch(opener, closer):  #745 (line in Coconut source)
            try:  #746 (line in Coconut source)
                _coconut_tre_check_0 = _process_emphasis is _coconut_recursive_func_2  #746 (line in Coconut source)
            except _coconut.NameError:  #746 (line in Coconut source)
                _coconut_tre_check_0 = False  #746 (line in Coconut source)
            if _coconut_tre_check_0:  #746 (line in Coconut source)
                (output, st,) = (output, _emphasized(output, st, opener, closer, kind.delimSpec),)  #746 (line in Coconut source)
                continue  #746 (line in Coconut source)
            else:  #746 (line in Coconut source)
                return _coconut_tail_call_of(_process_emphasis)(output, _emphasized(output, st, opener, closer, kind.delimSpec))  #746 (line in Coconut source)

        bottom = st.stackBottoms.get(bottom_key)  #747 (line in Coconut source)
        if opener is None or kind.delimSpec is not None and bottom is not None and posLE(opener.chunkPos, bottom):  #748 (line in Coconut source)
            try:  #749 (line in Coconut source)
                _coconut_tre_check_0 = _process_emphasis is _coconut_recursive_func_2  #749 (line in Coconut source)
            except _coconut.NameError:  #749 (line in Coconut source)
                _coconut_tre_check_0 = False  #749 (line in Coconut source)
            if _coconut_tre_check_0:  #749 (line in Coconut source)
                (output, st,) = (output, st._replace(  #749 (line in Coconut source)
                    leftCursor=right, rightCursor=right.right(), stackBottoms=st.stackBottoms | {bottom_key: closer.chunkPos}),)  #750 (line in Coconut source)
                continue  #749 (line in Coconut source)
            else:  #749 (line in Coconut source)
                return _coconut_tail_call_of(_process_emphasis)(output, st._replace(  #749 (line in Coconut source)
                    leftCursor=right, rightCursor=right.right(), stackBottoms=st.stackBottoms | {bottom_key: closer.chunkPos}))  #750 (line in Coconut source)

        if kind.delimSpec is not None:  #752 (line in Coconut source)
            try:  #753 (line in Coconut source)
                _coconut_tre_check_0 = _process_emphasis is _coconut_recursive_func_2  #753 (line in Coconut source)
            except _coconut.NameError:  #753 (line in Coconut source)
                _coconut_tre_check_0 = False  #753 (line in Coconut source)
            if _coconut_tre_check_0:  #753 (line in Coconut source)
                (output, st,) = (output, st._replace(leftCursor=left.left()),)  #753 (line in Coconut source)
                continue  #753 (line in Coconut source)
            else:  #753 (line in Coconut source)
                return _coconut_tail_call_of(_process_emphasis)(output, st._replace(leftCursor=left.left()))  #753 (line in Coconut source)

        try:  #754 (line in Coconut source)
            _coconut_tre_check_0 = _process_emphasis is _coconut_recursive_func_2  #754 (line in Coconut source)
        except _coconut.NameError:  #754 (line in Coconut source)
            _coconut_tre_check_0 = False  #754 (line in Coconut source)
        if _coconut_tre_check_0:  #754 (line in Coconut source)
            (output, st,) = (output, st._replace(leftCursor=right, rightCursor=right.right()),)  #754 (line in Coconut source)
            continue  #754 (line in Coconut source)
        else:  #754 (line in Coconut source)
            return _coconut_tail_call_of(_process_emphasis)(output, st._replace(leftCursor=right, rightCursor=right.right()))  #754 (line in Coconut source)
        return None  #730 (line in Coconut source)


_coconut_recursive_func_2 = _process_emphasis  #730 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_process_emphasis)  #730 (line in Coconut source)


@_coconut_tco  #757 (line in Coconut source)
def _emphasized(output: T.Any, st: DState, opener: Chunk, closer: Chunk, spec: FormattingSpec) -> DState:  #757 (line in Coconut source)
    """The state after what's between two delimiters has been put together."""  #758 (line in Coconut source)
    left = st.leftCursor  #759 (line in Coconut source)
    right = st.rightCursor  #760 (line in Coconut source)
    inside = _up_to(closer.chunkPos, left.afters)  #761 (line in Coconut source)
    both = min(len(opener.chunkToks), len(closer.chunkToks))  #762 (line in Coconut source)
    construct, n = _constructor(output, spec, both)  #763 (line in Coconut source)
    at = len(opener.chunkToks) - n  #764 (line in Coconut source)
    toks = opener.chunkToks[at:] + [tok for chunk in inside for tok in chunk.chunkToks] + closer.chunkToks[:n]  #765 (line in Coconut source)
    made = ranged(  #766 (line in Coconut source)
        output, _range(toks, incSourceColumn(closer.chunkPos, n)), construct(unChunks(output, inside)))  #767 (line in Coconut source)
    cursor = Cursor(  #769 (line in Coconut source)
        Chunk(Parsed(made), opener.chunkPos, toks),  #770 (line in Coconut source)
        (opener._replace(chunkToks=opener.chunkToks[:at]), left.befores) if at else left.befores,  #771 (line in Coconut source)
        (closer._replace(chunkToks=closer.chunkToks[n:]), right.afters) if n < len(closer.chunkToks) else right.afters)  #772 (line in Coconut source)
    return _coconut_tail_call_of(st._replace)(leftCursor=cursor, rightCursor=cursor.right())  #774 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_emphasized)  #757 (line in Coconut source)


if TYPE_CHECKING:  #777 (line in Coconut source)
    def _constructor(output: T.Any, spec: FormattingSpec, both: int) -> (_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], T.Any], int]):  #777 (line in Coconut source)
        """What to do with emphasized text, and how many delimiters that uses."""  #777 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #777 (line in Coconut source)
else:  #777 (line in Coconut source)
    @_coconut_match_params('0 output, spec, both', {"output": 'T.Any', "spec": 'FormattingSpec', "both": 'int', "return": '(_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], T.Any], int])'})  #777 (line in Coconut source)
    def _constructor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #777 (line in Coconut source)
        """What to do with emphasized text, and how many delimiters that uses."""  #777 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #777 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #777 (line in Coconut source)

        if TYPE_CHECKING:  #777 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #777 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #777 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #777 (line in Coconut source)
        if not _coconut_match_check_2:  #780 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #780 (line in Coconut source)
            if TYPE_CHECKING:  #780 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #780 (line in Coconut source)
                _coconut_match_set_name_both = _coconut_sentinel  #780 (line in Coconut source)
                func = _coconut_sentinel  #780 (line in Coconut source)
                both = _coconut_sentinel  #780 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("both" in _coconut_match_kwargs)):  #780 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #780 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("both")  #780 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, FormattingSpec):  #780 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_21, FormattingSpec, 'FormattingSpec', 0, ('formattingDoubleMatch',), dubstar=True)  #780 (line in Coconut source)
                    _coconut_match_set_name_both = _coconut_match_temp_22  #780 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #780 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut.getattr(_coconut_match_temp_21, 'formattingDoubleMatch', _coconut_sentinel)  #780 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut.dict((_coconut_match_temp_26, _coconut.getattr(obj, _coconut_match_temp_26)) for obj, obj_args in ((_coconut_match_temp_21, _coconut.getattr(_coconut_match_temp_21 if _coconut_is_data_type(FormattingSpec) else FormattingSpec, '__match_args__', ())),) for _coconut_match_temp_26 in obj_args[0:] if _coconut_match_temp_26 not in ('formattingDoubleMatch',))  #780 (line in Coconut source)
                        if (_coconut_match_temp_24 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_24, Just)):  #780 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut_matched_fields  #780 (line in Coconut source)
                            if _coconut_match_temp_27 is not None:  #780 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_27[0]  #780 (line in Coconut source)
                                if not _coconut_match_kwargs:  #780 (line in Coconut source)
                                    _coconut_match_check_2 = True  #780 (line in Coconut source)
            if _coconut_match_check_2:  #780 (line in Coconut source)
                func = _coconut_match_set_name_func  #780 (line in Coconut source)
                both = _coconut_match_set_name_both  #780 (line in Coconut source)
                if both >= 2:  #780 (line in Coconut source)

                    return (func, 2)  #780 (line in Coconut source)
                else:  #780 (line in Coconut source)
                    _coconut_match_check_2 = False  #780 (line in Coconut source)

        if not _coconut_match_check_2:  #781 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #781 (line in Coconut source)
            if TYPE_CHECKING:  #781 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #781 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #781 (line in Coconut source)
                func = _coconut_sentinel  #781 (line in Coconut source)
            if _coconut_match_args_len == 3:  #781 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #781 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, FormattingSpec):  #781 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_match_temp_28, FormattingSpec, 'FormattingSpec', 0, ('formattingSingleMatch',), dubstar=True)  #781 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #781 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut.getattr(_coconut_match_temp_28, 'formattingSingleMatch', _coconut_sentinel)  #781 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut.dict((_coconut_match_temp_32, _coconut.getattr(obj, _coconut_match_temp_32)) for obj, obj_args in ((_coconut_match_temp_28, _coconut.getattr(_coconut_match_temp_28 if _coconut_is_data_type(FormattingSpec) else FormattingSpec, '__match_args__', ())),) for _coconut_match_temp_32 in obj_args[0:] if _coconut_match_temp_32 not in ('formattingSingleMatch',))  #781 (line in Coconut source)
                        if (_coconut_match_temp_30 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_30, Just)):  #781 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  # type: _coconut_matched_fields  #781 (line in Coconut source)
                            if _coconut_match_temp_33 is not None:  #781 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_33[0]  #781 (line in Coconut source)
                                if not _coconut_match_kwargs:  #781 (line in Coconut source)
                                    _coconut_match_check_2 = True  #781 (line in Coconut source)
            if _coconut_match_check_2:  #781 (line in Coconut source)
                func = _coconut_match_set_name_func  #781 (line in Coconut source)

                return (func, 1)  #781 (line in Coconut source)

        if not _coconut_match_check_2:  #782 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #782 (line in Coconut source)
            if TYPE_CHECKING:  #782 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #782 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_sentinel  #782 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_sentinel  #782 (line in Coconut source)
                output = _coconut_sentinel  #782 (line in Coconut source)
                spec = _coconut_sentinel  #782 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("output" not in _coconut_match_kwargs) and ("spec" not in _coconut_match_kwargs):  #782 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_match_args[0]  #782 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_args[1]  #782 (line in Coconut source)
                if not _coconut_match_kwargs:  #782 (line in Coconut source)
                    _coconut_match_check_2 = True  #782 (line in Coconut source)
            if _coconut_match_check_2:  #782 (line in Coconut source)
                output = _coconut_match_set_name_output  #782 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #782 (line in Coconut source)

                _coconut_where_c_0 = str_(output, spec.formattingDelimChar)  #783 (line in Coconut source)


                return (lambda x: _joined(output, [_coconut_where_c_0, x, _coconut_where_c_0]), 1)  #782 (line in Coconut source)


        if _coconut_match_check_2 is False:  #777 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _constructor:', _coconut_match_args, _coconut_match_kwargs)  #777 (line in Coconut source)




def delimsMatch(opening: Chunk, closing: Chunk) -> bool:  #786 (line in Coconut source)
    """Whether the first of two chunks can open what the second closes."""  #787 (line in Coconut source)
    a = opening.chunkType  #788 (line in Coconut source)
    b = closing.chunkType  #789 (line in Coconut source)
    if not ((isinstance)(a, Delim) and (isinstance)(b, Delim)):  #790 (line in Coconut source)
        return False  #791 (line in Coconut source)
    ambiguous = a.delimCanOpen and a.delimCanClose or b.delimCanOpen and b.delimCanClose  #792 (line in Coconut source)
    return (  #793 (line in Coconut source)
        a.delimCanOpen  #794 (line in Coconut source)
        and b.delimCanClose  #795 (line in Coconut source)
        and a.delimType == b.delimType  #796 (line in Coconut source)
        and (not ambiguous or b.delimLength % 3 == 0 or (a.delimLength + b.delimLength) % 3 != 0)  #797 (line in Coconut source)
        and (  #798 (line in Coconut source)
            b.delimSpec is None  #799 (line in Coconut source)
            or isJust(b.delimSpec.formattingSingleMatch)  #800 (line in Coconut source)
            or isJust(b.delimSpec.formattingDoubleMatch) and min(len(opening.chunkToks), len(closing.chunkToks)) >= 2)  #801 (line in Coconut source)
        and opening.chunkToks != closing.chunkToks)  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delimsMatch)  #786 (line in Coconut source)


@_coconut_tco  #807 (line in Coconut source)
def unChunks(output: T.Any, chunks: Chunks) -> T.Any:  #807 (line in Coconut source)
    """What chunks are, all together: delimiters that are left over are only text."""  #808 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(output, (  #809 (line in Coconut source)
        _with_added(chunks, i, _unchunked(output, chunk)) for i, chunk in enumerate(chunks)  #810 (line in Coconut source)
        if not (isinstance)(chunk.chunkType, AddAttributes)))  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unChunks)  #807 (line in Coconut source)


@_coconut_tco  #815 (line in Coconut source)
def _with_added(chunks: Chunks, i: int, x: T.Any) -> T.Any:  #815 (line in Coconut source)
    if (i + 1 < len(chunks) and (isinstance)(chunks[i + 1].chunkType, AddAttributes)):  #817 (line in Coconut source)
        return _coconut_tail_call_of(addAttributes)(T.cast(AddAttributes, chunks[i + 1].chunkType).added, x)  #816 (line in Coconut source)
    return x  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_added)  #815 (line in Coconut source)


if TYPE_CHECKING:  #821 (line in Coconut source)
    @_coconut_tco  #821 (line in Coconut source)
    def _unchunked(output: T.Any, chunk: Chunk) -> T.Any:  #821 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #821 (line in Coconut source)
else:  #821 (line in Coconut source)
    @_coconut_tco  #821 (line in Coconut source)
    @_coconut_match_params('2 output, chunk', {"output": 'T.Any', "chunk": 'Chunk', "return": 'T.Any'})  #822 (line in Coconut source)
    def _unchunked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #821 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #821 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #821 (line in Coconut source)

        if TYPE_CHECKING:  #821 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #821 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #821 (line in Coconut source)
        if not _coconut_match_check_3:  #823 (line in Coconut source)
            if TYPE_CHECKING:  #823 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #823 (line in Coconut source)
                x = _coconut_sentinel  #823 (line in Coconut source)
            if _coconut_match_args_len == 2:  #823 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #823 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Chunk):  #823 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is Chunk and _coconut.len(_coconut_match_temp_34) == 3 else _coconut_match_data_fields(_coconut_match_temp_34, Chunk, 'Chunk', 3)  #823 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #823 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35[0]  #823 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_36, Parsed):  #823 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is Parsed and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, Parsed, 'Parsed', 1)  #823 (line in Coconut source)
                            if _coconut_match_temp_37 is not None:  #823 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_37[0]  #823 (line in Coconut source)
                                if not _coconut_match_kwargs:  #823 (line in Coconut source)
                                    _coconut_match_check_3 = True  #823 (line in Coconut source)
            if _coconut_match_check_3:  #823 (line in Coconut source)
                x = _coconut_match_set_name_x  #823 (line in Coconut source)

                return x  #823 (line in Coconut source)

        if not _coconut_match_check_3:  #824 (line in Coconut source)
            if TYPE_CHECKING:  #824 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #824 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_sentinel  #824 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #824 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_sentinel  #824 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_sentinel  #824 (line in Coconut source)
                _coconut_match_set_name_toks = _coconut_sentinel  #824 (line in Coconut source)
                output = _coconut_sentinel  #824 (line in Coconut source)
                c = _coconut_sentinel  #824 (line in Coconut source)
                spec = _coconut_sentinel  #824 (line in Coconut source)
                pos = _coconut_sentinel  #824 (line in Coconut source)
                toks = _coconut_sentinel  #824 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("output" not in _coconut_match_kwargs):  #824 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_match_args[0]  #824 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #824 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Chunk):  #824 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is Chunk and _coconut.len(_coconut_match_temp_38) == 3 else _coconut_match_data_fields(_coconut_match_temp_38, Chunk, 'Chunk', 3)  #824 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #824 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39[0]  #824 (line in Coconut source)
                        _coconut_match_set_name_pos = _coconut_match_temp_39[1]  #824 (line in Coconut source)
                        _coconut_match_set_name_toks = _coconut_match_temp_39[2]  #824 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_40, Delim):  #824 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Delim and _coconut.len(_coconut_match_temp_40) == 5 else _coconut_match_data_fields(_coconut_match_temp_40, Delim, 'Delim', 5)  #824 (line in Coconut source)
                            if _coconut_match_temp_41 is not None:  #824 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_41[0]  #824 (line in Coconut source)
                                _coconut_match_set_name_spec = _coconut_match_temp_41[4]  #824 (line in Coconut source)
                                if not _coconut_match_kwargs:  #824 (line in Coconut source)
                                    _coconut_match_check_3 = True  #824 (line in Coconut source)
            if _coconut_match_check_3:  #824 (line in Coconut source)
                output = _coconut_match_set_name_output  #824 (line in Coconut source)
                c = _coconut_match_set_name_c  #824 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #824 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #824 (line in Coconut source)
                toks = _coconut_match_set_name_toks  #824 (line in Coconut source)

                _coconut_where_unmatched_0 = c if spec is None else spec.formattingWhenUnmatched  #826 (line in Coconut source)
                _coconut_where_text_0 = untokenize(toks) if _coconut_where_unmatched_0 == c else _coconut_where_unmatched_0 * len(untokenize(toks))  #827 (line in Coconut source)
                return _coconut_tail_call_of(ranged)(output, SourceRange(((pos, incSourceColumn(pos, len(_coconut_where_text_0))),)), str_(output, _coconut_where_text_0))  #825 (line in Coconut source)


        if not _coconut_match_check_3:  #828 (line in Coconut source)
            if TYPE_CHECKING:  #828 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #828 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_sentinel  #828 (line in Coconut source)
                output = _coconut_sentinel  #828 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("output" not in _coconut_match_kwargs):  #828 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_match_args[0]  #828 (line in Coconut source)
                if not _coconut_match_kwargs:  #828 (line in Coconut source)
                    _coconut_match_check_3 = True  #828 (line in Coconut source)
            if _coconut_match_check_3:  #828 (line in Coconut source)
                output = _coconut_match_set_name_output  #828 (line in Coconut source)

                return _coconut_tail_call_of(noContent)(output)  #828 (line in Coconut source)


# Brackets:



        if _coconut_match_check_3 is False:  #821 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unchunked:', _coconut_match_args, _coconut_match_kwargs)  #821 (line in Coconut source)




@_coconut_tco  #834 (line in Coconut source)
def processBrackets(  #834 (line in Coconut source)
    output: T.Any, specs: _coconut.typing.Sequence[BracketedSpec], refs: ReferenceMap, chunks: Chunks, bottoms: _Bottoms  #835 (line in Coconut source)
    ) -> Either[DState, Chunks]:  #836 (line in Coconut source)
    """
    processBrackets :: IsInline a =>
      [BracketedSpec a] -> ReferenceMap -> [Chunk a] -> Map Text SourcePos -> Either (DState a) [Chunk a]
    -- Left if what's after a link has to be parsed again
    """  #841 (line in Coconut source)
    start = next((i for i, chunk in enumerate(chunks) if _is_delim("[", chunk)), None)  #842 (line in Coconut source)
    if start is None:  #843 (line in Coconut source)
        return _coconut_tail_call_of(Right)(chunks)  #844 (line in Coconut source)
    toks = [tok for chunk in chunks for tok in chunk.chunkToks]  #845 (line in Coconut source)
    source = _Source(toks, {tok.tokPos: i for i, tok in enumerate(toks)})  #846 (line in Coconut source)
    return _coconut_tail_call_of(_process_brackets)(output, specs, refs, source, _starting(chunks, start, bottoms))  #847 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(processBrackets)  #834 (line in Coconut source)


class _Source(_coconut.typing.NamedTuple("_Source", [("sourceToks", 'T.List[Tok]'), ("sourceIndex", 'T.Dict[SourcePos, int]')])):  #850 (line in Coconut source)
    """All of the tokens, and where the one at each position is."""  #851 (line in Coconut source)


    __slots__ = ()  #850 (line in Coconut source)
    _coconut_is_data = True  #850 (line in Coconut source)
    __match_args__ = ('sourceToks', 'sourceIndex')  #850 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #850 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #850 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #850 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #850 (line in Coconut source)
    def __eq__(self, other):  #850 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #850 (line in Coconut source)
    def __hash__(self):  #850 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #850 (line in Coconut source)
    if not TYPE_CHECKING:  #850 (line in Coconut source)
        sourceToks: T.List[Tok]  #850 (line in Coconut source)
        sourceIndex: T.Dict[SourcePos, int]  #850 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #850 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #850 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #850 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #850 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #850 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sourceToks, sourceIndex,) = _coconut.data_field_getters(2)  #850 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #850 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sourceToks', 'sourceIndex'))  #850 (line in Coconut source)

def _bracket_number(chunk: _coconut.typing.Optional[Chunk]) -> int:  #854 (line in Coconut source)
    return 1 if _is_delim("[", chunk) else -1 if _is_delim("]", chunk) else 0  #855 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracket_number)  #854 (line in Coconut source)


@_coconut_tco  #858 (line in Coconut source)
def _process_brackets(  #858 (line in Coconut source)
    output: T.Any, specs: _coconut.typing.Sequence[BracketedSpec], refs: ReferenceMap, source: _Source, st: DState  #859 (line in Coconut source)
    ) -> Either[DState, Chunks]:  #860 (line in Coconut source)
    while True:  #858 (line in Coconut source)
        left = st.leftCursor  #861 (line in Coconut source)
        right = st.rightCursor  #862 (line in Coconut source)
        opener = left.center  #863 (line in Coconut source)
        closer = right.center  #864 (line in Coconut source)
        if closer is None:  #865 (line in Coconut source)
            return _coconut_tail_call_of(Right)(_finished(st))  #866 (line in Coconut source)
        if opener is None or posLT(opener.chunkPos, st.absoluteBottom):  #867 (line in Coconut source)
            after = right.right()  #868 (line in Coconut source)
            try:  #869 (line in Coconut source)
                _coconut_tre_check_0 = _process_brackets is _coconut_recursive_func_3  #869 (line in Coconut source)
            except _coconut.NameError:  #869 (line in Coconut source)
                _coconut_tre_check_0 = False  #869 (line in Coconut source)
            if _coconut_tre_check_0:  #869 (line in Coconut source)
                (output, specs, refs, source, st,) = (output, specs, refs, source, DState(after, after, st.stackBottoms, closer.chunkPos),)  #869 (line in Coconut source)
                continue  #869 (line in Coconut source)
            else:  #869 (line in Coconut source)
                return _coconut_tail_call_of(_process_brackets)(output, specs, refs, source, DState(after, after, st.stackBottoms, closer.chunkPos))  #869 (line in Coconut source)

        if _is_delim("]", closer):  #870 (line in Coconut source)
            if not _is_delim("[", opener):  #871 (line in Coconut source)
                try:  #872 (line in Coconut source)
                    _coconut_tre_check_0 = _process_brackets is _coconut_recursive_func_3  #872 (line in Coconut source)
                except _coconut.NameError:  #872 (line in Coconut source)
                    _coconut_tre_check_0 = False  #872 (line in Coconut source)
                if _coconut_tre_check_0:  #872 (line in Coconut source)
                    (output, specs, refs, source, st,) = (output, specs, refs, source, st._replace(  #872 (line in Coconut source)
                        leftCursor=left.left(),  #873 (line in Coconut source)
                        middleBalance=st.middleBalance + _bracket_number(opener),  #874 (line in Coconut source)
                        middleHasBracket=st.middleHasBracket or _bracket_number(opener) != 0),)  #875 (line in Coconut source)
                    continue  #872 (line in Coconut source)
                else:  #872 (line in Coconut source)
                    return _coconut_tail_call_of(_process_brackets)(output, specs, refs, source, st._replace(  #872 (line in Coconut source)
                        leftCursor=left.left(),  #873 (line in Coconut source)
                        middleBalance=st.middleBalance + _bracket_number(opener),  #874 (line in Coconut source)
                        middleHasBracket=st.middleHasBracket or _bracket_number(opener) != 0))  #875 (line in Coconut source)

            if st.middleBalance != 0:  #877 (line in Coconut source)
                try:  #878 (line in Coconut source)
                    _coconut_tre_check_0 = _process_brackets is _coconut_recursive_func_3  #878 (line in Coconut source)
                except _coconut.NameError:  #878 (line in Coconut source)
                    _coconut_tre_check_0 = False  #878 (line in Coconut source)
                if _coconut_tre_check_0:  #878 (line in Coconut source)
                    (output, specs, refs, source, st,) = (output, specs, refs, source, st._replace(  #878 (line in Coconut source)
                        leftCursor=left.left(), middleBalance=st.middleBalance + 1, middleHasBracket=True),)  #879 (line in Coconut source)
                    continue  #878 (line in Coconut source)
                else:  #878 (line in Coconut source)
                    return _coconut_tail_call_of(_process_brackets)(output, specs, refs, source, st._replace(  #878 (line in Coconut source)
                        leftCursor=left.left(), middleBalance=st.middleBalance + 1, middleHasBracket=True))  #879 (line in Coconut source)

            _coconut_case_match_to_3 = _bracketed(output, specs, refs, source, st, opener, closer)  #881 (line in Coconut source)
            _coconut_case_match_check_3 = False  # type: _coconut.bool  #882 (line in Coconut source)
            if TYPE_CHECKING:  #882 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #882 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_sentinel  #882 (line in Coconut source)
                new = _coconut_sentinel  #882 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Just):  #882 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #882 (line in Coconut source)
                if _coconut_match_temp_42 is not None:  #882 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42[0]  #882 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_43) == 2) and (_coconut_match_temp_43[1] is True):  #882 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut_match_temp_43[0]  #882 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #882 (line in Coconut source)
            if _coconut_case_match_check_3:  #882 (line in Coconut source)
                new = _coconut_match_set_name_new  #882 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #882 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((new, True)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #882 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #882 (line in Coconut source)
                return _coconut_tail_call_of(Left)(new)  #883 (line in Coconut source)
            if _coconut_case_match_check_3 is False:  #884 (line in Coconut source)
                if TYPE_CHECKING:  #884 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #884 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_sentinel  #884 (line in Coconut source)
                    new = _coconut_sentinel  #884 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Just):  #884 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #884 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #884 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_44[0]  #884 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list) or _coconut.isinstance(_coconut_match_temp_45, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_45) == 2):  #884 (line in Coconut source)
                            _coconut_match_set_name_new = _coconut_match_temp_45[0]  #884 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #884 (line in Coconut source)
                if _coconut_case_match_check_3:  #884 (line in Coconut source)
                    new = _coconut_match_set_name_new  #884 (line in Coconut source)
                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_45, _coconut.str_like_types)):  #884 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((new, _)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #884 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #884 (line in Coconut source)
                    try:  #885 (line in Coconut source)
                        _coconut_tre_check_0 = _process_brackets is _coconut_recursive_func_3  #885 (line in Coconut source)
                    except _coconut.NameError:  #885 (line in Coconut source)
                        _coconut_tre_check_0 = False  #885 (line in Coconut source)
                    if _coconut_tre_check_0:  #885 (line in Coconut source)
                        (output, specs, refs, source, st,) = (output, specs, refs, source, new,)  #885 (line in Coconut source)
                        continue  #885 (line in Coconut source)
                    else:  #885 (line in Coconut source)
                        return _coconut_tail_call_of(_process_brackets)(output, specs, refs, source, new)  #885 (line in Coconut source)

            if _coconut_case_match_check_3 is False:  #886 (line in Coconut source)
                try:  #888 (line in Coconut source)
                    _coconut_tre_check_0 = _process_brackets is _coconut_recursive_func_3  #888 (line in Coconut source)
                except _coconut.NameError:  #888 (line in Coconut source)
                    _coconut_tre_check_0 = False  #888 (line in Coconut source)
                if _coconut_tre_check_0:  #888 (line in Coconut source)
                    (output, specs, refs, source, st,) = (output, specs, refs, source, st._replace(  #888 (line in Coconut source)
                        leftCursor=left.left(), rightCursor=_fix_single_quote(right.right()), middleHasBracket=True),)  #889 (line in Coconut source)
                    continue  #888 (line in Coconut source)
                else:  #888 (line in Coconut source)
                    return _coconut_tail_call_of(_process_brackets)(output, specs, refs, source, st._replace(  #888 (line in Coconut source)
                        leftCursor=left.left(), rightCursor=_fix_single_quote(right.right()), middleHasBracket=True))  #889 (line in Coconut source)

        if _is_delim("[", closer):  #891 (line in Coconut source)
            try:  #892 (line in Coconut source)
                _coconut_tre_check_0 = _process_brackets is _coconut_recursive_func_3  #892 (line in Coconut source)
            except _coconut.NameError:  #892 (line in Coconut source)
                _coconut_tre_check_0 = False  #892 (line in Coconut source)
            if _coconut_tre_check_0:  #892 (line in Coconut source)
                (output, specs, refs, source, st,) = (output, specs, refs, source, st._replace(  #892 (line in Coconut source)
                    leftCursor=right, rightCursor=right.right(), middleBalance=0, middleHasBracket=False),)  #893 (line in Coconut source)
                continue  #892 (line in Coconut source)
            else:  #892 (line in Coconut source)
                return _coconut_tail_call_of(_process_brackets)(output, specs, refs, source, st._replace(  #892 (line in Coconut source)
                    leftCursor=right, rightCursor=right.right(), middleBalance=0, middleHasBracket=False))  #893 (line in Coconut source)

        try:  #895 (line in Coconut source)
            _coconut_tre_check_0 = _process_brackets is _coconut_recursive_func_3  #895 (line in Coconut source)
        except _coconut.NameError:  #895 (line in Coconut source)
            _coconut_tre_check_0 = False  #895 (line in Coconut source)
        if _coconut_tre_check_0:  #895 (line in Coconut source)
            (output, specs, refs, source, st,) = (output, specs, refs, source, st._replace(rightCursor=right.right()),)  #895 (line in Coconut source)
            continue  #895 (line in Coconut source)
        else:  #895 (line in Coconut source)
            return _coconut_tail_call_of(_process_brackets)(output, specs, refs, source, st._replace(rightCursor=right.right()))  #895 (line in Coconut source)
        return None  #858 (line in Coconut source)


_coconut_recursive_func_3 = _process_brackets  #858 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_process_brackets)  #858 (line in Coconut source)


@_coconut_tco  #898 (line in Coconut source)
def _bracketed(  #898 (line in Coconut source)
    output: T.Any, specs: _coconut.typing.Sequence[BracketedSpec], refs: ReferenceMap, source: _Source, st: DState, opener: Chunk, closer: Chunk  #899 (line in Coconut source)
    ) -> Maybe[(_coconut.typing.Tuple[DState, bool])]:  #900 (line in Coconut source)
    """
    The state after the brackets of a link (or something like that), and
    whether that ended in the middle of a chunk. Nothing if they're not one.
    """  #904 (line in Coconut source)
    left = st.leftCursor  #905 (line in Coconut source)
    right = st.rightCursor  #906 (line in Coconut source)
    toks = source.sourceToks  #907 (line in Coconut source)
    open_at = source.sourceIndex[opener.chunkPos]  #908 (line in Coconut source)
    close_at = source.sourceIndex[closer.chunkPos]  #909 (line in Coconut source)
    text = "" if st.middleHasBracket or close_at - open_at > 1000 else untokenize(toks[open_at + 1:close_at])  #910 (line in Coconut source)
    before: _coconut.typing.Optional[Chunk] = left.befores[0] if left.befores else None  #911 (line in Coconut source)

    @_coconut_tco  #913 (line in Coconut source)
    def is_possible(spec: BracketedSpec) -> bool:  #913 (line in Coconut source)
        bottom = st.stackBottoms.get(spec.bracketedName)  #914 (line in Coconut source)
        if TYPE_CHECKING:  #915 (line in Coconut source)
            return (bottom is None or posLT(bottom, opener.chunkPos)) and (  #915 (line in Coconut source)
                maybe(True, lambda c: _is_delim(c, before) and len(T.cast(Chunk, before).chunkToks) == 1, spec.bracketedPrefix))  #916 (line in Coconut source)
        else:  #915 (line in Coconut source)
            if not (bottom is None):  #915 (line in Coconut source)
                _coconut_tail_operand_3 = posLT(bottom, opener.chunkPos)  #915 (line in Coconut source)
                if not _coconut_tail_operand_3:  #915 (line in Coconut source)
                    return _coconut_tail_operand_3  #915 (line in Coconut source)
            return _coconut_tail_call_of(maybe)(True, lambda c: _is_delim(c, before) and len(T.cast(Chunk, before).chunkToks) == 1, spec.bracketedPrefix)  #916 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_possible, None, lambda: {"BracketedSpec": lambda: BracketedSpec, "bool": lambda: bool})  #913 (line in Coconut source)


    ending: Parsec[(_coconut.typing.Tuple[BracketedSpec, _coconut.typing.Callable[[T.Any], T.Any]])] = choice([  #919 (line in Coconut source)
        spec.bracketedSuffix(refs, text if len(text) <= 999 else "").__fmap__(_coconut_partial((_coconut_comma_op), spec)) for spec in specs if is_possible(spec)])  #920 (line in Coconut source)
# (from the middle of the tokens, since copying the rest of them for each bracket would take long)
    after = close_at + 1  #923 (line in Coconut source)
    _coconut_case_match_to_4 = _parse(ending, after, _State(toks, 0, incSourceColumn(closer.chunkPos, 1), after, ()), ())  #924 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #925 (line in Coconut source)
    if TYPE_CHECKING:  #925 (line in Coconut source)
        _coconut_match_set_name_spec = _coconut_sentinel  #925 (line in Coconut source)
        _coconut_match_set_name_construct = _coconut_sentinel  #925 (line in Coconut source)
        _coconut_match_set_name_stop = _coconut_sentinel  #925 (line in Coconut source)
        _coconut_match_set_name_there = _coconut_sentinel  #925 (line in Coconut source)
        spec = _coconut_sentinel  #925 (line in Coconut source)
        construct = _coconut_sentinel  #925 (line in Coconut source)
        stop = _coconut_sentinel  #925 (line in Coconut source)
        there = _coconut_sentinel  #925 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, _Ok):  #925 (line in Coconut source)
        _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_4, _Ok, '_Ok', 4)  # type: _coconut_matched_fields  #925 (line in Coconut source)
        if _coconut_match_temp_46 is not None:  #925 (line in Coconut source)
            _coconut_match_temp_47 = _coconut_match_temp_46[0]  #925 (line in Coconut source)
            _coconut_match_set_name_stop = _coconut_match_temp_46[1]  #925 (line in Coconut source)
            _coconut_match_set_name_there = _coconut_match_temp_46[2]  #925 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 2):  #925 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_temp_47[0]  #925 (line in Coconut source)
                _coconut_match_set_name_construct = _coconut_match_temp_47[1]  #925 (line in Coconut source)
                _coconut_case_match_check_4 = True  #925 (line in Coconut source)
    if _coconut_case_match_check_4:  #925 (line in Coconut source)
        spec = _coconut_match_set_name_spec  #925 (line in Coconut source)
        construct = _coconut_match_set_name_construct  #925 (line in Coconut source)
        stop = _coconut_match_set_name_stop  #925 (line in Coconut source)
        there = _coconut_match_set_name_there  #925 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #925 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case _Ok((spec, construct), stop, there, _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #925 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #925 (line in Coconut source)
        has_prefix = isJust(spec.bracketedPrefix)  #926 (line in Coconut source)
        start = left.left() if has_prefix else left  #927 (line in Coconut source)
        first = T.cast(Chunk, before) if has_prefix else opener  #928 (line in Coconut source)
        end = there.pos  #929 (line in Coconut source)
        used = toks[source.sourceIndex[first.chunkPos]:stop]  #930 (line in Coconut source)
        made = ranged(  #931 (line in Coconut source)
            output,  #932 (line in Coconut source)
            _range(used, end),  #933 (line in Coconut source)
            construct(unChunks(output, processEmphasis(output, _up_to(closer.chunkPos, left.afters)))))  #934 (line in Coconut source)
        made_chunk = Chunk(Parsed(made), first.chunkPos, used)  #936 (line in Coconut source)
        rest = _skip_to(end, right.afters)  #937 (line in Coconut source)
# (the rest of a chunk that the link ended in)
        missing = toks[stop:source.sourceIndex[rest[0].chunkPos] if rest else len(toks)]  #939 (line in Coconut source)
        to_come = (Chunk(Parsed(noContent(output)), end, missing), rest) if missing else rest  #940 (line in Coconut source)
        inside_done = st._replace(middleBalance=0, middleHasBracket=False)  #941 (line in Coconut source)
        if not to_come:  #942 (line in Coconut source)
            return _coconut_tail_call_of(Just)((inside_done._replace(rightCursor=Cursor(None, (made_chunk, start.befores), ())), False))  #943 (line in Coconut source)
        return _coconut_tail_call_of(Just)((inside_done._replace(  #944 (line in Coconut source)
            leftCursor=Cursor(made_chunk, start.befores, to_come),  #945 (line in Coconut source)
            rightCursor=_fix_single_quote(Cursor(to_come[0], (made_chunk, start.befores), to_come[1])),  #946 (line in Coconut source)
            stackBottoms=(  #947 (line in Coconut source)
                st.stackBottoms if spec.bracketedNests  #948 (line in Coconut source)
                else st.stackBottoms | {spec.bracketedName: opener.chunkPos})),  #949 (line in Coconut source)
            bool(missing)))  #951 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #952 (line in Coconut source)
        return nothing  #953 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracketed)  #898 (line in Coconut source)


if TYPE_CHECKING:  #956 (line in Coconut source)
    def _fix_single_quote(cursor: Cursor) -> Cursor:  #956 (line in Coconut source)
        """A "'" after "]" is an apostrophe."""  #956 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #956 (line in Coconut source)
else:  #956 (line in Coconut source)
    @_coconut_match_params('0 cursor', {"cursor": 'Cursor', "return": 'Cursor'})  #956 (line in Coconut source)
    def _fix_single_quote(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #956 (line in Coconut source)
        """A "'" after "]" is an apostrophe."""  #956 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #956 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #956 (line in Coconut source)

        if TYPE_CHECKING:  #956 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #956 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #956 (line in Coconut source)
        if not _coconut_match_check_4:  #959 (line in Coconut source)
            if TYPE_CHECKING:  #959 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #959 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_sentinel  #959 (line in Coconut source)
                _coconut_match_set_name_toks = _coconut_sentinel  #959 (line in Coconut source)
                _coconut_match_set_name_befores = _coconut_sentinel  #959 (line in Coconut source)
                _coconut_match_set_name_afters = _coconut_sentinel  #959 (line in Coconut source)
                rest = _coconut_sentinel  #959 (line in Coconut source)
                pos = _coconut_sentinel  #959 (line in Coconut source)
                toks = _coconut_sentinel  #959 (line in Coconut source)
                befores = _coconut_sentinel  #959 (line in Coconut source)
                afters = _coconut_sentinel  #959 (line in Coconut source)
            if _coconut_match_args_len == 1:  #959 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #959 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Cursor):  #959 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is Cursor and _coconut.len(_coconut_match_temp_48) == 3 else _coconut_match_data_fields(_coconut_match_temp_48, Cursor, 'Cursor', 3)  #959 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #959 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_49[0]  #959 (line in Coconut source)
                        _coconut_match_set_name_befores = _coconut_match_temp_49[1]  #959 (line in Coconut source)
                        _coconut_match_set_name_afters = _coconut_match_temp_49[2]  #959 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_50, Chunk):  #959 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is Chunk and _coconut.len(_coconut_match_temp_50) == 3 else _coconut_match_data_fields(_coconut_match_temp_50, Chunk, 'Chunk', 3)  #959 (line in Coconut source)
                            if _coconut_match_temp_51 is not None:  #959 (line in Coconut source)
                                _coconut_match_temp_52 = _coconut_match_temp_51[0]  #959 (line in Coconut source)
                                _coconut_match_set_name_pos = _coconut_match_temp_51[1]  #959 (line in Coconut source)
                                _coconut_match_set_name_toks = _coconut_match_temp_51[2]  #959 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_52, Delim):  #959 (line in Coconut source)
                                    _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_52, Delim, 'Delim', 2, star=True)  #959 (line in Coconut source)
                                    if (_coconut_match_temp_53 is not None) and (_coconut_match_temp_53[0] == "'"):  #959 (line in Coconut source)
                                        _coconut_match_set_name_rest = _coconut_match_temp_53[2:]  #959 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #959 (line in Coconut source)
                                            _coconut_match_check_4 = True  #959 (line in Coconut source)
            if _coconut_match_check_4:  #959 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #959 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #959 (line in Coconut source)
                toks = _coconut_match_set_name_toks  #959 (line in Coconut source)
                befores = _coconut_match_set_name_befores  #959 (line in Coconut source)
                afters = _coconut_match_set_name_afters  #959 (line in Coconut source)

                return Cursor(Chunk(Delim("'", False, *rest), pos, toks), befores, afters)  #960 (line in Coconut source)

        if not _coconut_match_check_4:  #961 (line in Coconut source)
            if TYPE_CHECKING:  #961 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #961 (line in Coconut source)
                _coconut_match_set_name_cursor = _coconut_sentinel  #961 (line in Coconut source)
                cursor = _coconut_sentinel  #961 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cursor" in _coconut_match_kwargs)):  #961 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cursor")  #961 (line in Coconut source)
                _coconut_match_set_name_cursor = _coconut_match_temp_54  #961 (line in Coconut source)
                if not _coconut_match_kwargs:  #961 (line in Coconut source)
                    _coconut_match_check_4 = True  #961 (line in Coconut source)
            if _coconut_match_check_4:  #961 (line in Coconut source)
                cursor = _coconut_match_set_name_cursor  #961 (line in Coconut source)

                return cursor  #961 (line in Coconut source)


# Links:


#: defaultFormattingSpecs :: IsInline il => [FormattingSpec il]

        if _coconut_match_check_4 is False:  #956 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fix_single_quote:', _coconut_match_args, _coconut_match_kwargs)  #956 (line in Coconut source)




defaultFormattingSpecs: T.List[FormattingSpec] = [  #968 (line in Coconut source)
    FormattingSpec("*", True, False, Just(emph), Just(strong), "*"),  #969 (line in Coconut source)
    FormattingSpec("_", False, False, Just(emph), Just(strong), "_")]  #970 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #968 (line in Coconut source)


@_coconut_tco  #974 (line in Coconut source)
def _suffix(make: _coconut.typing.Callable[[str, str, T.Any], T.Any], refs: ReferenceMap, text: str) -> Parsec[_coconut.typing.Callable[[T.Any], T.Any]]:  #974 (line in Coconut source)
    return _coconut_tail_call_of(pLink(refs, text).__fmap__)(lambda info:  #975 (line in Coconut source)
        (lambda x: addAttributes(info.linkAttributes, make(info.linkDestination, info.linkTitle, x))))  #976 (line in Coconut source)


#: linkSpec :: IsInline il => BracketedSpec il
#: -- links aren't inside of other links
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_suffix)  #974 (line in Coconut source)


linkSpec = BracketedSpec("Link", False, nothing, Just(")"), _coconut_partial(_suffix, link))  #982 (line in Coconut source)

#: imageSpec :: IsInline il => BracketedSpec il
imageSpec = BracketedSpec("Image", True, Just("!"), Just(")"), _coconut_partial(_suffix, image))  #985 (line in Coconut source)

#: defaultBracketedSpecs :: IsInline il => [BracketedSpec il]
defaultBracketedSpecs: T.List[BracketedSpec] = [imageSpec, linkSpec]  #988 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #988 (line in Coconut source)


@_coconut_tco  #991 (line in Coconut source)
def pLink(refs: ReferenceMap, text: str) -> Parsec[LinkInfo]:  #991 (line in Coconut source)
    """
    pLink :: ReferenceMap -> Text -> Parsec [Tok] s LinkInfo
    -- what comes after the "]" of a link whose text this is
    """  #995 (line in Coconut source)
    return _coconut_tail_call_of(_inline_link.__alt__)(_reference_link(refs, text))  #996 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pLink)  #991 (line in Coconut source)


@lazy  #999 (line in Coconut source)
@do  #1000 (line in Coconut source)
async def _inline_link_() -> Parsec[LinkInfo]:  #1001 (line in Coconut source)
    await symbol("(")  #1002 (line in Coconut source)
    await optional(whitespace)  #1003 (line in Coconut source)
    target = await pLinkDestination  #1004 (line in Coconut source)
    title = await option("", try_(whitespace.__bind__(lambda _: pLinkTitle)).__fmap__(unEntity))  #1005 (line in Coconut source)
    await optional(whitespace)  #1006 (line in Coconut source)
    await symbol(")")  #1007 (line in Coconut source)
    return pure(LinkInfo(untokenize(target), title))  #1008 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inline_link_)  #999 (line in Coconut source)


_inline_link: Parsec[LinkInfo] = try_(_inline_link_)  #1011 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1011 (line in Coconut source)


@do  #1014 (line in Coconut source)
async def _reference_link(refs: ReferenceMap, text: str) -> Parsec[LinkInfo]:  #1015 (line in Coconut source)
    name = await option(text, pLinkLabel)  #1016 (line in Coconut source)
    found = lookupReference(LinkInfo, name or text, refs)  #1017 (line in Coconut source)
    return maybe(parserZero, pure, found)  #1018 (line in Coconut source)


#: pEscapedSymbol :: Monad m => ParsecT [Tok] s m Tok
#: -- a backslash and a symbol of ASCII's are that symbol

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reference_link)  #1014 (line in Coconut source)


pEscapedSymbol: Parsec[Tok] = symbol("\\").__bind__(lambda tok: option(tok, satisfyTok(_is_ascii_symbol)))  #1023 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1023 (line in Coconut source)

#: pEscaped :: Monad m => ParsecT [Tok] s m Tok
#: -- also with the end of a line
pEscaped: Parsec[Tok] = symbol("\\").__bind__(lambda tok: option(tok, satisfyTok(_is_escapable)))  #1027 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1027 (line in Coconut source)


@lazy  #1030 (line in Coconut source)
@do  #1031 (line in Coconut source)
async def _angle_destination() -> Parsec[T.List[Tok]]:  #1032 (line in Coconut source)
    await symbol("<")  #1033 (line in Coconut source)
    toks = await many(choice([  #1034 (line in Coconut source)
        satisfyTok(lambda tok: tok.tokContents not in ("<", ">", "\\", "&") and not (isinstance)(tok.tokType, LineEnd)),  #1035 (line in Coconut source)
        pEscaped,  #1036 (line in Coconut source)
        pEntity,  #1037 (line in Coconut source)
        symbol("&")]))  #1038 (line in Coconut source)
    await symbol(">")  #1040 (line in Coconut source)
    return pure(toks)  #1041 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_angle_destination)  #1030 (line in Coconut source)


def _is_in_destination(tok: Tok) -> bool:  #1044 (line in Coconut source)
    _coconut_case_match_to_5 = tok.tokType  #1044 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1045 (line in Coconut source)
    if TYPE_CHECKING:  #1045 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1045 (line in Coconut source)
        _coconut_match_set_name_c = _coconut_sentinel  #1045 (line in Coconut source)
        c = _coconut_sentinel  #1045 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Symbol):  #1045 (line in Coconut source)
        _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_5, Symbol, 'Symbol', 1)  # type: _coconut_matched_fields  #1045 (line in Coconut source)
        if _coconut_match_temp_55 is not None:  #1045 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_55[0]  #1045 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1045 (line in Coconut source)
    if _coconut_case_match_check_5:  #1045 (line in Coconut source)
        c = _coconut_match_set_name_c  #1045 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1045 (line in Coconut source)
        return c >= " " and c != "\x7f"  #1045 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1046 (line in Coconut source)
        if TYPE_CHECKING:  #1046 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1046 (line in Coconut source)
        _coconut_case_match_check_5 = True  #1046 (line in Coconut source)
        if _coconut_case_match_check_5:  #1046 (line in Coconut source)
            _coconut_case_match_check_5 = False  #1046 (line in Coconut source)
            if not _coconut_case_match_check_5:  #1046 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_5, Spaces):  #1046 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_5, Spaces, 'Spaces', 0)  # type: _coconut_matched_fields  #1046 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #1046 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #1046 (line in Coconut source)

            if not _coconut_case_match_check_5:  #1046 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_5, LineEnd):  #1046 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_case_match_to_5, LineEnd, 'LineEnd', 0)  # type: _coconut_matched_fields  #1046 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #1046 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #1046 (line in Coconut source)


        if _coconut_case_match_check_5 is True:  #1046 (line in Coconut source)
            return False  #1046 (line in Coconut source)
    return True  #1047 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_in_destination)  #1044 (line in Coconut source)


@do  #1050 (line in Coconut source)
async def _destination(parens: int, done: T.Any) -> Parsec[T.List[Tok]]:  #1051 (line in Coconut source)
    """The rest of a destination, inside this many parentheses. (done has its tokens so far, with the last first.)"""  #1052 (line in Coconut source)
    await guard_(parens <= 32)  #1053 (line in Coconut source)
    tok = await option(None, pEntity.__alt__(satisfyTok(  #1054 (line in Coconut source)
        lambda tok: _is_in_destination(tok) and not (parens == 0 and tok.tokContents == ")"))))  #1055 (line in Coconut source)
    if tok is None:  #1057 (line in Coconut source)
        await guard_(parens == 0)  #1058 (line in Coconut source)
        return pure([*unfold(lambda rest: rest or None, done),][::-1])  #1059 (line in Coconut source)
    if (isinstance)(tok.tokType, WordChars):  #1060 (line in Coconut source)
        return _destination(parens, (tok, done))  #1061 (line in Coconut source)
    if tok.tokContents == "\\":  #1062 (line in Coconut source)
        escaped = await option(tok, satisfyTok(_is_ascii_symbol))  #1063 (line in Coconut source)
        return _destination(parens, (escaped, done))  #1064 (line in Coconut source)
    return _destination(parens + (tok.tokContents == "(") - (tok.tokContents == ")"), (tok, done))  #1065 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_destination)  #1050 (line in Coconut source)


@lazy  #1068 (line in Coconut source)
@do  #1069 (line in Coconut source)
async def _normal_destination() -> Parsec[T.List[Tok]]:  #1070 (line in Coconut source)
    toks = await _destination(0, ())  #1071 (line in Coconut source)
    if not toks:  #1072 (line in Coconut source)
        await lookAhead(symbol(")"))  #1073 (line in Coconut source)
    return pure(toks)  #1074 (line in Coconut source)


#: pLinkDestination :: Monad m => ParsecT [Tok] s m [Tok]

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normal_destination)  #1068 (line in Coconut source)


pLinkDestination: Parsec[T.List[Tok]] = _angle_destination.__alt__(_normal_destination)  #1078 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1078 (line in Coconut source)


@_coconut_tco  #1081 (line in Coconut source)
def _in_between(opening: str, closing: str) -> Parsec[T.List[Tok]]:  #1081 (line in Coconut source)
    @do  #1082 (line in Coconut source)
    async def inside() -> Parsec[T.List[Tok]]:  #1083 (line in Coconut source)
        await symbol(opening)  #1084 (line in Coconut source)
        toks = await many(pEscapedSymbol.__alt__(satisfyTok(lambda tok: tok.tokContents not in (opening, closing))))  #1085 (line in Coconut source)
        await symbol(closing)  #1086 (line in Coconut source)
        return pure(toks)  #1087 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inside, None, lambda: {"Parsec": lambda: Parsec, "T": lambda: T, "Tok": lambda: Tok})  #1082 (line in Coconut source)


    return _coconut_tail_call_of(try_)(inside())  #1089 (line in Coconut source)


#: pLinkTitle :: Monad m => ParsecT [Tok] s m [Tok]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_between)  #1081 (line in Coconut source)


pLinkTitle: Parsec[T.List[Tok]] = choice([_in_between('"', '"'), _in_between("'", "'"), _in_between("(", ")")])  #1093 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1093 (line in Coconut source)


@lazy  #1096 (line in Coconut source)
@do  #1097 (line in Coconut source)
async def _label() -> Parsec[str]:  #1098 (line in Coconut source)
    await symbol("[")  #1099 (line in Coconut source)
    _, toks = await withRaw(many(pEscaped.__alt__(satisfyTok(lambda tok: tok.tokContents not in ("]", "[")))))  #1100 (line in Coconut source)
    await symbol("]")  #1101 (line in Coconut source)
    text = untokenize(toks)  #1102 (line in Coconut source)
    await guard_(len(text) <= 999)  #1103 (line in Coconut source)
    return pure(text)  #1104 (line in Coconut source)


#: pLinkLabel :: Monad m => ParsecT [Tok] s m Text

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label)  #1096 (line in Coconut source)


pLinkLabel: Parsec[str] = try_(_label)  #1108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1108 (line in Coconut source)


__all__ = [  #1111 (line in Coconut source)
    "FormattingSpec",  #1112 (line in Coconut source)
    "BracketedSpec",  #1113 (line in Coconut source)
    "InlineParserSpec",  #1114 (line in Coconut source)
    "anyTokenStart",  #1115 (line in Coconut source)
    "startsWith",  #1116 (line in Coconut source)
    "IPState",  #1117 (line in Coconut source)
    "getOutput",  #1118 (line in Coconut source)
    "getReferenceMap",  #1119 (line in Coconut source)
    "getPrecedingTokType",  #1120 (line in Coconut source)
    "ChunkType",  #1121 (line in Coconut source)
    "Chunk",  #1122 (line in Coconut source)
    "mkInlineParser",  #1123 (line in Coconut source)
    "withAttributes",  #1124 (line in Coconut source)
    "defaultInlineParser",  #1125 (line in Coconut source)
    "defaultInlineParserSpec",  #1126 (line in Coconut source)
    "pBacktickSpan",  #1127 (line in Coconut source)
    "normalizeCodeSpan",  #1128 (line in Coconut source)
    "Cursor",  #1129 (line in Coconut source)
    "DState",  #1130 (line in Coconut source)
    "processEmphasis",  #1131 (line in Coconut source)
    "delimsMatch",  #1132 (line in Coconut source)
    "unChunks",  #1133 (line in Coconut source)
    "processBrackets",  #1134 (line in Coconut source)
    "defaultFormattingSpecs",  #1135 (line in Coconut source)
    "linkSpec",  #1136 (line in Coconut source)
    "imageSpec",  #1137 (line in Coconut source)
    "defaultBracketedSpecs",  #1138 (line in Coconut source)
    "pLink",  #1139 (line in Coconut source)
    "pEscapedSymbol",  #1140 (line in Coconut source)
    "pEscaped",  #1141 (line in Coconut source)
    "pLinkDestination",  #1142 (line in Coconut source)
    "pLinkTitle",  #1143 (line in Coconut source)
    "pLinkLabel",  #1144 (line in Coconut source)
    "InlineParser",  #1145 (line in Coconut source)
    "Chunks",  #1146 (line in Coconut source)
    "Delim",  #1147 (line in Coconut source)
    "Parsed",  #1148 (line in Coconut source)
    "AddAttributes"]  #1149 (line in Coconut source)
