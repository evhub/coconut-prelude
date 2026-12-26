#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x71658846

# Compiled with Coconut version 3.4.0-post_dev75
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


class FormattingSpec(_coconut.NamedTuple("FormattingSpec", [("formattingDelimChar", 'str'), ("formattingIntraWord", 'bool'), ("formattingIgnorePunctuation", 'bool'), ("formattingSingleMatch", 'Maybe[_coconut.typing.Callable[[T.Any], T.Any]]'), ("formattingDoubleMatch", 'Maybe[_coconut.typing.Callable[[T.Any], T.Any]]'), ("formattingWhenUnmatched", 'str')])):  #93 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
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

class BracketedSpec(_coconut.NamedTuple("BracketedSpec", [("bracketedName", 'str'), ("bracketedNests", 'bool'), ("bracketedPrefix", 'Maybe[str]'), ("bracketedSuffixEnd", 'Maybe[str]'), ("bracketedSuffix", '_coconut.typing.Callable[[ReferenceMap, str], Parsec[_coconut.typing.Callable[[T.Any], T.Any]]]')])):  #113 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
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

class InlineParserSpec(_coconut.NamedTuple("InlineParserSpec", [("inlineParserStartsWith", 'Maybe[T.Tuple[TokType, ...]]'), ("inlineParserParser", 'InlineParser[T.Any]')])):  #133 (line in Coconut source)
    """
    data InlineParserSpec m a = InlineParserSpec
      { inlineParserStartsWith :: Maybe [TokType], inlineParserParser :: InlineParser m a }
    -- a parser, and the kinds of tokens that it can start with
    """  #141 (line in Coconut source)


    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('inlineParserStartsWith', 'inlineParserParser')  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #133 (line in Coconut source)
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

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #144 (line in Coconut source)
if TYPE_CHECKING:  #144 (line in Coconut source)
    InlineParser = _coconut.TypeAliasType("InlineParser", 'Parsec[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    InlineParser = _coconut_type_alias('InlineParser', 'Parsec[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #144 (line in Coconut source)



def anyTokenStart(p: InlineParser[T.Any]) -> InlineParserSpec:  #147 (line in Coconut source)
    """
    anyTokenStart :: InlineParser m a -> InlineParserSpec m a
    """  #150 (line in Coconut source)
    return InlineParserSpec(nothing, p)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyTokenStart)  #147 (line in Coconut source)


def startsWith(kinds: _coconut.typing.Iterable[TokType], p: InlineParser[T.Any]) -> InlineParserSpec:  #154 (line in Coconut source)
    """
    startsWith :: [TokType] -> InlineParser m a -> InlineParserSpec m a
    """  #157 (line in Coconut source)
    return InlineParserSpec(Just(tuple(kinds)), p)  #158 (line in Coconut source)


# The parser's state:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startsWith)  #154 (line in Coconut source)


class IPState(_coconut.NamedTuple("IPState", [("ipOutput", 'T.Any'), ("backtickSpans", 'frozendict[int, T.Tuple[SourcePos, ...]]'), ("ipReferenceMap", 'ReferenceMap'), ("precedingTokTypes", 'T.Dict[SourcePos, TokType]'), ("attributeParser", 'InlineParser[Attributes]'), ("ipEnders", 'Enders')])):  #164 (line in Coconut source)
    """
    data IPState m
    -- the state of an InlineParser. ipOutput is the type to parse to
    """  #175 (line in Coconut source)


    #: getOutput :: InlineParser m (Proxy a)
    #: -- the type to parse to, which `str_`, `code`, and so on need. (In Haskell,
    #: --  it's in the parser's type)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('ipOutput', 'backtickSpans', 'ipReferenceMap', 'precedingTokTypes', 'attributeParser', 'ipEnders')  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        ipOutput: T.Any  #164 (line in Coconut source)
        backtickSpans: frozendict[int, T.Tuple[SourcePos, ...]]  #164 (line in Coconut source)
        ipReferenceMap: ReferenceMap  #164 (line in Coconut source)
        precedingTokTypes: T.Dict[SourcePos, TokType]  #164 (line in Coconut source)
        attributeParser: InlineParser[Attributes]  #164 (line in Coconut source)
        ipEnders: Enders  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ipOutput, backtickSpans, ipReferenceMap, precedingTokTypes, attributeParser, ipEnders,) = _coconut.data_field_getters(6)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ipOutput', 'backtickSpans', 'ipReferenceMap', 'precedingTokTypes', 'attributeParser', 'ipEnders'))  #164 (line in Coconut source)

getOutput: InlineParser[T.Any] = getState.__fmap__(((lambda _coconut_obj: _coconut_obj.ipOutput) if TYPE_CHECKING else _coconut.operator.attrgetter("ipOutput")))  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #181 (line in Coconut source)

#: getReferenceMap :: InlineParser m ReferenceMap
getReferenceMap: InlineParser[ReferenceMap] = getState.__fmap__(((lambda _coconut_obj: _coconut_obj.ipReferenceMap) if TYPE_CHECKING else _coconut.operator.attrgetter("ipReferenceMap")))  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)


@lazy  #187 (line in Coconut source)
@do  #188 (line in Coconut source)
async def _preceding() -> InlineParser[Maybe[TokType]]:  #189 (line in Coconut source)
    pos = await getPosition  #190 (line in Coconut source)
    st = await getState  #191 (line in Coconut source)
    found: _coconut.typing.Optional[TokType] = st.precedingTokTypes.get(pos)  #192 (line in Coconut source)
    return pure(nothing if found is None else Just(found))  #193 (line in Coconut source)


#: getPrecedingTokType :: InlineParser m (Maybe TokType)
#: -- what's before a delimiter, or a word that comes after a symbol

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_preceding)  #187 (line in Coconut source)


getPrecedingTokType: InlineParser[Maybe[TokType]] = _preceding  #198 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #198 (line in Coconut source)


# Chunks:


class _coconut_union_ChunkType(_coconut.union_base):  #204 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    if TYPE_CHECKING:  #204 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Delim], _coconut.typing.Type[Parsed], _coconut.typing.Type[AddAttributes]], ...]]'  #204 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ChunkType]]'  #204 (line in Coconut source)
    else:  #204 (line in Coconut source)
        _coconut_union_variants = ('Delim', 'Parsed', 'AddAttributes')  #204 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ChunkType = _coconut.class_named(_coconut_py_str('ChunkType'))(_coconut_union_ChunkType)  #204 (line in Coconut source)
class Delim(_coconut_union_ChunkType, _coconut.NamedTuple("Delim", [("delimType", 'str'), ("delimCanOpen", 'bool'), ("delimCanClose", 'bool'), ("delimLength", 'int'), ("delimSpec", '_coconut.typing.Optional[FormattingSpec]')]), _coconut.union_variant):  #205 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ('delimType', 'delimCanOpen', 'delimCanClose', 'delimLength', 'delimSpec')  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        delimType: str  #205 (line in Coconut source)
        delimCanOpen: bool  #205 (line in Coconut source)
        delimCanClose: bool  #205 (line in Coconut source)
        delimLength: int  #205 (line in Coconut source)
        delimSpec: _coconut.typing.Optional[FormattingSpec]  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (delimType, delimCanOpen, delimCanClose, delimLength, delimSpec,) = _coconut.data_field_getters(5)  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('delimType', 'delimCanOpen', 'delimCanClose', 'delimLength', 'delimSpec'))  #205 (line in Coconut source)

class Parsed(_coconut_union_ChunkType, _coconut.NamedTuple("Parsed", [("parsed", 'T.Any')]), _coconut.union_variant):  #213 (line in Coconut source)
    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ('parsed',)  #213 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        parsed: T.Any  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parsed,) = _coconut.data_field_getters(1)  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parsed',))  #213 (line in Coconut source)
class AddAttributes(_coconut_union_ChunkType, _coconut.NamedTuple("AddAttributes", [("added", 'Attributes')]), _coconut.union_variant):  #214 (line in Coconut source)
    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('added',)  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        added: Attributes  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (added,) = _coconut.data_field_getters(1)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('added',))  #214 (line in Coconut source)


if TYPE_CHECKING:  #204 (line in Coconut source)
    ChunkType = Delim | Parsed | AddAttributes  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    _coconut_union_ChunkType.__union_variants__ = (Delim, Parsed, AddAttributes)  #204 (line in Coconut source)
    _coconut_union_ChunkType.__union__ = _coconut_union_ChunkType  #204 (line in Coconut source)
    ChunkType = _coconut_union_ChunkType  #204 (line in Coconut source)

class Chunk(_coconut.NamedTuple("Chunk", [("chunkType", 'ChunkType'), ("chunkPos", 'SourcePos'), ("chunkToks", 'T.List[Tok]')])):  #217 (line in Coconut source)
    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ('chunkType', 'chunkPos', 'chunkToks')  #217 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        chunkType: ChunkType  #217 (line in Coconut source)
        chunkPos: SourcePos  #217 (line in Coconut source)
        chunkToks: T.List[Tok]  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #217 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #217 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chunkType, chunkPos, chunkToks,) = _coconut.data_field_getters(3)  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chunkType', 'chunkPos', 'chunkToks'))  #217 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    Chunks = _coconut.TypeAliasType("Chunks", 'T.List[Chunk]')  # type: _coconut.typing.TypeAlias  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    Chunks = _coconut_type_alias('Chunks', 'T.List[Chunk]', _coconut.globals())  #220 (line in Coconut source)



def mkInlineParser(  #223 (line in Coconut source)
    output: T.Any,  #224 (line in Coconut source)
    bracketedSpecs: _coconut.typing.Sequence[BracketedSpec],  #225 (line in Coconut source)
    formattingSpecs: _coconut.typing.Sequence[FormattingSpec],  #226 (line in Coconut source)
    parserSpecs: _coconut.typing.Sequence[InlineParserSpec],  #227 (line in Coconut source)
    attributeParsers: _coconut.typing.Sequence[InlineParser[Attributes]]) -> _coconut.typing.Callable[[ReferenceMap, T.List[Tok]], Either[ParseError, T.Any]]:  #228 (line in Coconut source)
    """
    mkInlineParser :: (Monad m, IsInline a) => [BracketedSpec a] -> [FormattingSpec a] -> [InlineParserSpec m a]
      -> [InlineParser m Attributes] -> ReferenceMap -> [Tok] -> m (Either ParseError a)
    -- first, it's given the type to parse to
    """  #234 (line in Coconut source)
    formats = _formats(formattingSpecs)  #235 (line in Coconut source)
    delimiters = frozenset("[]").union(  #236 (line in Coconut source)
        formats, *((  #237 (line in Coconut source)
                (maybe)("", ident,  #240 (line in Coconut source)
                spec.bracketedPrefix), (maybe)("", ident, spec.bracketedSuffixEnd))  #241 (line in Coconut source)
            for spec in bracketedSpecs))  #243 (line in Coconut source)
    chunk = _chunk(formats, delimiters, parserSpecs, choice(attributeParsers))  #246 (line in Coconut source)

    @_coconut_tco  #248 (line in Coconut source)
    def chunks(refs: ReferenceMap, toks: T.List[Tok]) -> Either[ParseError, Chunks]:  #248 (line in Coconut source)
        return _coconut_tail_call_of(runParser)(  #249 (line in Coconut source)
            (setPosition(toks[0].tokPos) if toks else pure(())).__bind__(lambda _: many(chunk)).__bind__(  #250 (line in Coconut source)
                lambda found: eof.__fmap__(const(found))),  #251 (line in Coconut source)
            IPState(  #253 (line in Coconut source)
                output,  #254 (line in Coconut source)
                _backticks(toks),  #255 (line in Coconut source)
                refs,  #256 (line in Coconut source)
                _preceding_types(delimiters, toks),  #257 (line in Coconut source)
                choice(attributeParsers),  #258 (line in Coconut source)
                endersOf(toks)),  #259 (line in Coconut source)
            "source",  #261 (line in Coconut source)
            toks)  #262 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunks, None, lambda: {"ReferenceMap": lambda: ReferenceMap, "T": lambda: T, "Tok": lambda: Tok, "Either": lambda: Either, "ParseError": lambda: ParseError, "Chunks": lambda: Chunks})  #248 (line in Coconut source)


    @_coconut_tco  #265 (line in Coconut source)
    def go(  #265 (line in Coconut source)
        refs: ReferenceMap,  #266 (line in Coconut source)
        before: Chunks,  #267 (line in Coconut source)
        toks: T.List[Tok],  #268 (line in Coconut source)
        bottoms: _Bottoms  #269 (line in Coconut source)
        ) -> Either[ParseError, Chunks]:  #270 (line in Coconut source)
        while True:  #265 (line in Coconut source)
            _coconut_case_match_to_0 = chunks(refs, toks)  #271 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #272 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #272 (line in Coconut source)
                found = _coconut_sentinel  #272 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right):  #272 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #272 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_0[0]  #272 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #272 (line in Coconut source)
            if _coconut_case_match_check_0:  #272 (line in Coconut source)
                found = _coconut_match_set_name_found  #272 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #272 (line in Coconut source)
                _coconut_case_match_to_1 = processBrackets(output, bracketedSpecs, refs, before + found, bottoms)  #273 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #274 (line in Coconut source)
                if TYPE_CHECKING:  #274 (line in Coconut source)
                    _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #274 (line in Coconut source)
                    _coconut_match_set_name_st = _coconut_sentinel  #274 (line in Coconut source)
                    st = _coconut_sentinel  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Left):  #274 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #274 (line in Coconut source)
                        _coconut_match_set_name_st = _coconut_match_temp_1[0]  #274 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #274 (line in Coconut source)
                if _coconut_case_match_check_1:  #274 (line in Coconut source)
                    st = _coconut_match_set_name_st  #274 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #274 (line in Coconut source)
                    # (a link ended in the middle of a chunk, so what's after it is parsed again)
                    right: Cursor = st.rightCursor  #276 (line in Coconut source)
                    rest = ([] if right.center is None else [right.center,]) + _items(  #277 (line in Coconut source)
                        right.afters)  #278 (line in Coconut source)
                    try:  #280 (line in Coconut source)
                        _coconut_tre_check_0 = go is _coconut_recursive_func_0  #280 (line in Coconut source)
                    except _coconut.NameError:  #280 (line in Coconut source)
                        _coconut_tre_check_0 = False  #280 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #280 (line in Coconut source)
                        (refs, before, toks, bottoms,) = (  #280 (line in Coconut source)
                            refs,  #281 (line in Coconut source)
                            _items(right.befores)[::-1],  #282 (line in Coconut source)
                            [t for c in rest for t in c.chunkToks],  #283 (line in Coconut source)
                            st.stackBottoms,)  #284 (line in Coconut source)
                        continue  #280 (line in Coconut source)
                    else:  #280 (line in Coconut source)
                        return _coconut_tail_call_of(go)(  #280 (line in Coconut source)
                            refs,  #281 (line in Coconut source)
                            _items(right.befores)[::-1],  #282 (line in Coconut source)
                            [t for c in rest for t in c.chunkToks],  #283 (line in Coconut source)
                            st.stackBottoms)  #284 (line in Coconut source)

                if _coconut_case_match_check_1 is False:  #286 (line in Coconut source)
                    if TYPE_CHECKING:  #286 (line in Coconut source)
                        done = _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #286 (line in Coconut source)
                        try: assert not _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left)  #286 (line in Coconut source)
                        finally: pass  #286 (line in Coconut source)
                    done = _coconut_case_match_to_1  #286 (line in Coconut source)
                    return T.cast(T.Any, done)  #287 (line in Coconut source)
            else:  #288 (line in Coconut source)
                if TYPE_CHECKING:  #288 (line in Coconut source)
                    failed = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #288 (line in Coconut source)
                    try: assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #288 (line in Coconut source)
                    finally: pass  #288 (line in Coconut source)
                failed = _coconut_case_match_to_0  #288 (line in Coconut source)
                return failed  #289 (line in Coconut source)
            return None  #265 (line in Coconut source)
    _coconut_recursive_func_0 = go  #265 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None,  #265 (line in Coconut source)
        lambda: {"ReferenceMap": lambda: ReferenceMap,  #266 (line in Coconut source)
        "Chunks": lambda: Chunks,  #267 (line in Coconut source)
        "T": lambda: T, "Tok": lambda: Tok,  #268 (line in Coconut source)
        "_Bottoms": lambda: _Bottoms,  #269 (line in Coconut source)
        "Either": lambda: Either, "ParseError": lambda: ParseError})  #270 (line in Coconut source)


    return lambda refs, toks: (fmap)(  #291 (line in Coconut source)
        _coconut_base_compose(_coconut_partial(processEmphasis, output), (_coconut_partial(unChunks, output), 0, False)),  #292 (line in Coconut source)
        go(refs, [], _stripped(toks), frozendict()))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkInlineParser)  #223 (line in Coconut source)


def _is_white(tok: Tok) -> bool:  #296 (line in Coconut source)
    return (isinstance)(tok.tokType, (Spaces, LineEnd))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_white)  #296 (line in Coconut source)


def _stripped(toks: T.List[Tok]) -> T.List[Tok]:  #299 (line in Coconut source)
    _coconut_where_start_0 = next((i for i, tok in enumerate(toks) if not _is_white(tok)), len(toks))  #301 (line in Coconut source)
    _coconut_where_end_0 = next((  #302 (line in Coconut source)
            i + 1  #304 (line in Coconut source)
            for i in range(len(toks) - 1, _coconut_where_start_0 - 1, -1)  #305 (line in Coconut source)
            if not _is_white(toks[i]))  #306 (line in Coconut source)
        , _coconut_where_start_0)  #307 (line in Coconut source)


    return toks[_coconut_where_start_0:_coconut_where_end_0]  #300 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stripped)  #299 (line in Coconut source)


def _formats(specs: _coconut.typing.Sequence[FormattingSpec]) -> T.Dict[str, FormattingSpec]:  #312 (line in Coconut source)
    """The specs by their characters. Two of the same character are joined: one can be for singles, and another for doubles."""  #313 (line in Coconut source)

    @_coconut_tco  #315 (line in Coconut source)
    def joined(later: _coconut.typing.Optional[FormattingSpec], spec: FormattingSpec) -> FormattingSpec:  #315 (line in Coconut source)
        if later is None:  #316 (line in Coconut source)
            return spec  #316 (line in Coconut source)
        return _coconut_tail_call_of(later._replace)(  #316 (line in Coconut source)
            formattingSingleMatch=later.formattingSingleMatch if isJust(  #317 (line in Coconut source)
                later.formattingSingleMatch  #318 (line in Coconut source)
            ) else spec.formattingSingleMatch,  #319 (line in Coconut source)
            formattingDoubleMatch=later.formattingDoubleMatch if isJust(  #320 (line in Coconut source)
                later.formattingDoubleMatch  #321 (line in Coconut source)
            ) else spec.formattingDoubleMatch)  #322 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(joined, None, lambda: {"_coconut": lambda: _coconut, "FormattingSpec": lambda: FormattingSpec})  #315 (line in Coconut source)


    return reduce(  #325 (line in Coconut source)
        lambda found, spec: {  #326 (line in Coconut source)
            **found,  #327 (line in Coconut source)
            spec.formattingDelimChar: joined(found.get(spec.formattingDelimChar), spec)},  #328 (line in Coconut source)
        reversed(specs), {})  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_formats)  #312 (line in Coconut source)


def _dispatch(  #335 (line in Coconut source)
    specs: _coconut.typing.Sequence[InlineParserSpec]) -> (  #336 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Callable[[TokType], InlineParser[T.Any]], T.Container[TokType]]):  #337 (line in Coconut source)
    """The parsers to try at each kind of token, and the kinds that have any."""  #338 (line in Coconut source)
    kinds = {  #339 (line in Coconut source)
        kind for spec in specs for kind in maybe((), ident, spec.inlineParserStartsWith)}  #340 (line in Coconut source)
    always = choice([  #342 (line in Coconut source)
            spec.inlineParserParser  #344 (line in Coconut source)
            for spec in specs  #345 (line in Coconut source)
            if not isJust(spec.inlineParserStartsWith)])  #346 (line in Coconut source)
    table = {  #349 (line in Coconut source)
        kind: choice([  #350 (line in Coconut source)
                spec.inlineParserParser  #352 (line in Coconut source)
                for spec in specs  #353 (line in Coconut source)
                if maybe(True, (_coconut_partial(_coconut_in, kind)), spec.inlineParserStartsWith)])  #354 (line in Coconut source)
        for kind in kinds}  #357 (line in Coconut source)
    return (  #359 (line in Coconut source)
        lambda kind: table.get(kind, always),  #360 (line in Coconut source)
        frozenset(kinds) if always is parserZero else _Everything())  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dispatch)  #335 (line in Coconut source)


class _Everything():  #365 (line in Coconut source)
    def __contains__(self, _: T.Any) -> bool:  #366 (line in Coconut source)
        return True  #366 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #366 (line in Coconut source)

def _plain_kinds(specs: _coconut.typing.Sequence[InlineParserSpec]) -> _coconut.typing.Callable[[TokType], bool]:  #369 (line in Coconut source)
    """Whether tokens of a kind are only text, for parsers with CommonMark's own."""  #370 (line in Coconut source)
    others = [spec for spec in specs if spec is not defaultInlineParserSpec]  #371 (line in Coconut source)
    special = {Symbol(c) for c in "\\`&<"}.union(  #372 (line in Coconut source)
        *(maybe((), ident, spec.inlineParserStartsWith) for spec in others))  #373 (line in Coconut source)
    ours = len(others) < len(specs) and all(  #375 (line in Coconut source)
        (isJust(spec.inlineParserStartsWith) for spec in others))  #376 (line in Coconut source)
    return lambda kind: ours and kind not in special  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain_kinds)  #369 (line in Coconut source)


def _preceding_types(  #381 (line in Coconut source)
    delimiters: frozenset[str],  #382 (line in Coconut source)
    toks: T.List[Tok]  #383 (line in Coconut source)
    ) -> T.Dict[SourcePos, TokType]:  #384 (line in Coconut source)
    # (what's before each delimiter, and before each word that comes after a symbol)
    return {  #386 (line in Coconut source)
        tok.tokPos: before for tok,  #387 (line in Coconut source)
        before in zip(toks, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [LineEnd(),], lambda: map(((lambda _coconut_obj: _coconut_obj.tokType) if TYPE_CHECKING else _coconut.operator.attrgetter("tokType")), toks)))))  #388 (line in Coconut source)
        if tok.tokContents in delimiters or (isinstance)(tok.tokType, WordChars) and (isinstance)(before, Symbol)}  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_preceding_types)  #381 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _backticks(toks: T.List[Tok]) -> frozendict[int, T.Tuple[SourcePos, ...]]:  #393 (line in Coconut source)
    """Where there are this many backticks in a row, for each number of them."""  #394 (line in Coconut source)
    starts = [  #395 (line in Coconut source)
        i for i, tok in enumerate(toks)  #396 (line in Coconut source)
        if tok.tokContents == "`" and (i == 0 or toks[i - 1].tokContents != "`")]  #397 (line in Coconut source)
    found = collectby(_coconut_partial(_run_length, "`", toks), starts, value_func=lambda i: toks[i].tokPos)  #399 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(((n, tuple(positions)) for n, positions in found.items()))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_backticks)  #393 (line in Coconut source)


def _run_length(c: str, toks: _coconut.typing.Sequence[Tok], start: int) -> int:  #403 (line in Coconut source)
    """How many of this character there are in a row."""  #404 (line in Coconut source)
    return (  #405 (line in Coconut source)
        next((i for i in range(start, len(toks)) if toks[i].tokContents != c), len(toks))  #406 (line in Coconut source)
        - start)  #407 (line in Coconut source)


# Parsing chunks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_length)  #403 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def _chunk(  #414 (line in Coconut source)
    formats: T.Dict[str, FormattingSpec],  #415 (line in Coconut source)
    delimiters: frozenset[str],  #416 (line in Coconut source)
    specs: _coconut.typing.Sequence[InlineParserSpec],  #417 (line in Coconut source)
    attributes: InlineParser[Attributes]  #418 (line in Coconut source)
    ) -> InlineParser[Chunk]:  #419 (line in Coconut source)
    parsers, kinds = _dispatch(specs)  #420 (line in Coconut source)
    delimiter = _coconut_partial(_delimiter, formats, delimiters)  #421 (line in Coconut source)
    either_ = attributes.__fmap__(AddAttributes).__alt__(  #422 (line in Coconut source)
        _inlines(parsers, delimiters, _plain_kinds(specs)).__fmap__(Parsed))  #423 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #425 (line in Coconut source)
        if TYPE_CHECKING:  #425 (line in Coconut source)
            pos = _coconut.typing.cast(_coconut.typing.Any, None)  #426 (line in Coconut source)
        else:  #425 (line in Coconut source)
            try: pos = _coconut_lambda_locals_0['pos'] if 'pos' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #425 (line in Coconut source)
            except _coconut.NameError: pass  #425 (line in Coconut source)
        if TYPE_CHECKING:  #425 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Chunk(found, pos, toks)) for [found, toks] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #426 (line in Coconut source)
        else:  #425 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #425 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #425 (line in Coconut source)
                if TYPE_CHECKING:  #425 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_sentinel  #425 (line in Coconut source)
                    _coconut_match_set_name_toks = _coconut_sentinel  #425 (line in Coconut source)
                    found = _coconut_sentinel  #425 (line in Coconut source)
                    toks = _coconut_sentinel  #425 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #426 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #425 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #425 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((found, toks))', _coconut_match_args, _coconut_match_kwargs)  #425 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #425 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #425 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((found, toks))', _coconut_match_args, _coconut_match_kwargs)  #425 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_2[0]  #425 (line in Coconut source)
                _coconut_match_set_name_toks = _coconut_match_temp_2[1]  #425 (line in Coconut source)
                if _coconut_match_kwargs:  #425 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((found, toks))', _coconut_match_args, _coconut_match_kwargs)  #425 (line in Coconut source)
                found = _coconut_match_set_name_found  #425 (line in Coconut source)
                toks = _coconut_match_set_name_toks  #425 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #425 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((found, toks))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #425 (line in Coconut source)
                return Chunk(found, pos, toks)  #426 (line in Coconut source)

        return _coconut_lambda_0  #425 (line in Coconut source)
    parsed = getPosition.__bind__(  #425 (line in Coconut source)
        lambda pos: withRaw(either_).__fmap__(((lambda _coconut_lambda_arg_0: ([(Chunk(found, pos, toks)) for [found, toks] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: pos, ))))))  #426 (line in Coconut source)

    @_coconut_tco  #429 (line in Coconut source)
    def quick(st: _State, idx: int) -> _coconut.typing.Union[_Ok, _Error]:  #429 (line in Coconut source)
        """A delimiter that nothing else can start with."""  #430 (line in Coconut source)
        at = idx - st.base  #431 (line in Coconut source)
        here = at < len(st.inp) and st.inp[at].tokType not in kinds  #432 (line in Coconut source)
        if here:  #433 (line in Coconut source)
            return _coconut_tail_call_of(delimiter)(st, idx)  #433 (line in Coconut source)
        return _coconut_tail_call_of(_failed)(st, idx)  #433 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(quick, None, lambda: {"_State": lambda: _State, "int": lambda: int, "_coconut": lambda: _coconut, "_Ok": lambda: _Ok, "_Error": lambda: _Error})  #429 (line in Coconut source)


    return _coconut_tail_call_of(choice)([_Prim(quick), parsed, _Prim(delimiter)])  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk)  #414 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def _delimiter(  #438 (line in Coconut source)
    formats: T.Dict[str, FormattingSpec],  #439 (line in Coconut source)
    delimiters: frozenset[str],  #440 (line in Coconut source)
    st: _State,  #441 (line in Coconut source)
    idx: int) -> _coconut.typing.Union[_Ok, _Error]:  #442 (line in Coconut source)
    start = idx - st.base  #444 (line in Coconut source)
    if start >= len(st.inp) or st.inp[start].tokContents not in delimiters:  #445 (line in Coconut source)
        return _coconut_tail_call_of(_failed)(st, idx)  #446 (line in Coconut source)
    tok = st.inp[start]  #447 (line in Coconut source)
    c = tok.tokContents  #448 (line in Coconut source)
    spec = formats.get(c)  #449 (line in Coconut source)
    end = start + (1 if spec is None else _run_length(c, st.inp, start))  #450 (line in Coconut source)
    after: TokType = st.inp[end].tokType if end < len(st.inp) else LineEnd()  #451 (line in Coconut source)
    before = st.user.precedingTokTypes.get(tok.tokPos)  #452 (line in Coconut source)
    symbols_matter = spec is None or not spec.formattingIgnorePunctuation  #453 (line in Coconut source)
    white_before = (isinstance)(before, (Spaces, UnicodeSpace, LineEnd))  #454 (line in Coconut source)
    white_after = (isinstance)(after, (Spaces, UnicodeSpace, LineEnd))  #455 (line in Coconut source)
    symbol_before = symbols_matter and (isinstance)(before, Symbol)  #456 (line in Coconut source)
    symbol_after = symbols_matter and (isinstance)(after, Symbol)  #457 (line in Coconut source)
    left = not white_after and (not symbol_after or white_before or symbol_before)  #458 (line in Coconut source)
    right = not white_before and (not symbol_before or white_after or symbol_after)  #459 (line in Coconut source)
    anywhere = spec is None or spec.formattingIntraWord  #460 (line in Coconut source)
    kind = Delim(  #461 (line in Coconut source)
        c,  #462 (line in Coconut source)
        left and (anywhere or not right or symbol_before),  #463 (line in Coconut source)
        right and (anywhere or not left or symbol_after),  #464 (line in Coconut source)
        end - start,  #465 (line in Coconut source)
        spec)  #466 (line in Coconut source)
    return _coconut_tail_call_of(_moved)(Chunk(kind, tok.tokPos, st.inp[start:end]), st, idx, end + st.base)  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delimiter)  #438 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #472 (line in Coconut source)

@do  #471 (line in Coconut source)
async def withAttributes(p: InlineParser[_coconut_typevar_A_1]) -> InlineParser[_coconut_typevar_A_1]:  #472 (line in Coconut source)
    """
    withAttributes :: (IsInline a, Monad m) => InlineParser m a -> InlineParser m a
    -- p, with any attributes that come after it
    """  #476 (line in Coconut source)
    x = await p  #477 (line in Coconut source)
    st = await getState  #478 (line in Coconut source)
    return option(  #479 (line in Coconut source)
        x, st.attributeParser.__fmap__(lambda attributes: addAttributes(attributes, x)))  #480 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAttributes)  #471 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def _inlines(  #484 (line in Coconut source)
    parsers: _coconut.typing.Callable[[TokType], InlineParser[T.Any]],  #485 (line in Coconut source)
    delimiters: frozenset[str],  #486 (line in Coconut source)
    is_plain: _coconut.typing.Callable[[TokType], bool]  #487 (line in Coconut source)
    ) -> InlineParser[T.Any]:  #488 (line in Coconut source)
    """One or more inlines, up to a delimiter."""  #489 (line in Coconut source)

    @do  #491 (line in Coconut source)
    async def parsed() -> InlineParser[T.Any]:  #492 (line in Coconut source)
        tok = await lookAhead(anyTok)  #493 (line in Coconut source)
        x, toks = await withRaw(parsers(tok.tokType))  #494 (line in Coconut source)
        end = await getPosition  #495 (line in Coconut source)
        output = await getOutput  #496 (line in Coconut source)
        return pure(ranged(output, _range(toks, end), x))  #497 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed, None, lambda: {"InlineParser": lambda: InlineParser, "T": lambda: T})  #491 (line in Coconut source)


    @do  #499 (line in Coconut source)
    async def fallback() -> InlineParser[T.Any]:  #500 (line in Coconut source)
        tok = await satisfyTok(lambda tok: tok.tokContents not in delimiters)  #501 (line in Coconut source)
        end = await getPosition  #502 (line in Coconut source)
        output = await getOutput  #503 (line in Coconut source)
        return pure(  #504 (line in Coconut source)
            ranged(  #505 (line in Coconut source)
                output, SourceRange(((tok.tokPos, end),)), str_(output, tok.tokContents)))  #506 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fallback, None, lambda: {"InlineParser": lambda: InlineParser, "T": lambda: T})  #499 (line in Coconut source)


    return _coconut_tail_call_of(many1(_Prim(_coconut_partial(_plain_run, delimiters, is_plain)).__alt__(withAttributes(parsed().__alt__(fallback())))).__bind__)(  #510 (line in Coconut source)
        lambda found: getOutput.__fmap__(lambda output: _joined(output, found)))  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inlines)  #484 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def _plain_run(  #515 (line in Coconut source)
    delimiters: frozenset[str],  #516 (line in Coconut source)
    is_plain: _coconut.typing.Callable[[TokType], bool],  #517 (line in Coconut source)
    st: _State,  #518 (line in Coconut source)
    idx: int) -> _coconut.typing.Union[_Ok, _Error]:  #519 (line in Coconut source)
    """The tokens from here that are only text, which most are, in one step."""  #521 (line in Coconut source)
    toks = st.inp  #522 (line in Coconut source)
    start = idx - st.base  #523 (line in Coconut source)

    def goes_on(at: int) -> bool:  #525 (line in Coconut source)
        tok = toks[at]  #526 (line in Coconut source)
        after = toks[at + 1] if at + 1 < len(toks) else None  #527 (line in Coconut source)
        return (  #528 (line in Coconut source)
            tok.tokContents not in delimiters  #529 (line in Coconut source)
            and is_plain(tok.tokType)  #530 (line in Coconut source)
            # (which can be a hard line break)
            and not (  #532 (line in Coconut source)
                (isinstance)(tok.tokType, Spaces)  #533 (line in Coconut source)
                and after is not None  #534 (line in Coconut source)
                and (isinstance)(after.tokType, LineEnd))  #535 (line in Coconut source)
            # (which can be attributes of this token)
            and (after is None or after.tokContents != "{"))  #538 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(goes_on, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #525 (line in Coconut source)


    end = next((at for at in range(start, len(toks)) if not goes_on(at)), len(toks))  #541 (line in Coconut source)
    if end == start:  #542 (line in Coconut source)
        return _coconut_tail_call_of(_failed)(st, idx)  #543 (line in Coconut source)
    output = st.user.ipOutput  #544 (line in Coconut source)
    done = _moved(None, st, idx, end + st.base)  #545 (line in Coconut source)
    if not (defines)(output, "__ranged__"):  #546 (line in Coconut source)
        return _coconut_tail_call_of(done._replace)(  #547 (line in Coconut source)
            value=_joined(output, map(_coconut_partial(_plain, output), toks[start:end])))  #548 (line in Coconut source)
    ends = _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [tok.tokPos for tok in toks[start + 1:end]], lambda: [done.state.pos,])))  #550 (line in Coconut source)
    return _coconut_tail_call_of(done._replace)(value=_joined(output, (  #551 (line in Coconut source)
        ranged(output, _range([tok,], pos), _plain(output, tok))  #552 (line in Coconut source)
        for tok, pos in zip(toks[start:end], ends))))  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain_run)  #515 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def _plain(output: T.Any, tok: Tok) -> T.Any:  #557 (line in Coconut source)
    if (isinstance)(tok.tokType, LineEnd):  #560 (line in Coconut source)
        return _coconut_tail_call_of(softBreak)(output)  #559 (line in Coconut source)
    return _coconut_tail_call_of(str_)(output, tok.tokContents)  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #557 (line in Coconut source)


def _joined(output: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #565 (line in Coconut source)
    return reduce(  #565 (line in Coconut source)
        mappend, xs, noContent(output))  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #565 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def _range(toks: T.List[Tok], end: SourcePos) -> SourceRange:  #570 (line in Coconut source)
    """The parts of lines that toks, which go up to end, are on."""  #571 (line in Coconut source)
    if not toks:  #572 (line in Coconut source)
        return _coconut_tail_call_of(SourceRange)(())  #572 (line in Coconut source)
    if toks[0].tokPos.sourceLine == end.sourceLine:  #572 (line in Coconut source)
        return _coconut_tail_call_of(SourceRange)(((toks[0].tokPos, end),))  #572 (line in Coconut source)
    return _coconut_tail_call_of(SourceRange)(tuple(_line_ranges(toks, end)))  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_range)  #570 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def _line_ranges(toks: T.List[Tok], end: SourcePos) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[SourcePos, SourcePos])]:  #577 (line in Coconut source)
    while True:  #577 (line in Coconut source)
        n = next(  #578 (line in Coconut source)
            (i for i, tok in enumerate(toks) if (isinstance)(tok.tokType, LineEnd)), len(toks))  #579 (line in Coconut source)
        if n == len(toks):  #581 (line in Coconut source)
            return [(toks[0].tokPos, end),] if toks else []  #582 (line in Coconut source)
        if n == 0:  #583 (line in Coconut source)
            try:  #584 (line in Coconut source)
                _coconut_tre_check_0 = _line_ranges is _coconut_recursive_func_1  #584 (line in Coconut source)
            except _coconut.NameError:  #584 (line in Coconut source)
                _coconut_tre_check_0 = False  #584 (line in Coconut source)
            if _coconut_tre_check_0:  #584 (line in Coconut source)
                (toks, end,) = (toks[1:], end,)  #584 (line in Coconut source)
                continue  #584 (line in Coconut source)
            else:  #584 (line in Coconut source)
                return _coconut_tail_call_of(_line_ranges)(toks[1:], end)  #584 (line in Coconut source)

        # (lines that go on at the first column are one part)
        if n + 1 < len(toks) and toks[n + 1].tokPos.sourceColumn == 1:  #586 (line in Coconut source)
            try:  #587 (line in Coconut source)
                _coconut_tre_check_0 = _line_ranges is _coconut_recursive_func_1  #587 (line in Coconut source)
            except _coconut.NameError:  #587 (line in Coconut source)
                _coconut_tre_check_0 = False  #587 (line in Coconut source)
            if _coconut_tre_check_0:  #587 (line in Coconut source)
                (toks, end,) = ([toks[0], *toks[n + 1:]], end,)  #587 (line in Coconut source)
                continue  #587 (line in Coconut source)
            else:  #587 (line in Coconut source)
                return _coconut_tail_call_of(_line_ranges)([toks[0], *toks[n + 1:]], end)  #587 (line in Coconut source)

        return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [(toks[0].tokPos, toks[n].tokPos),], lambda: _line_ranges(toks[n + 1:], end))))  #588 (line in Coconut source)
        return None  #577 (line in Coconut source)





_coconut_recursive_func_1 = _line_ranges  #577 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_ranges)  #577 (line in Coconut source)


# CommonMark's own inlines, except for emphasis and links:
@do  #594 (line in Coconut source)
async def _break(output: T.Any, tok: Tok) -> InlineParser[T.Any]:  #595 (line in Coconut source)
    if len(tok.tokContents) >= 2:  #596 (line in Coconut source)
        await lineEnd  #597 (line in Coconut source)
        return pure(lineBreak(output))  #598 (line in Coconut source)
    await lookAhead(lineEnd)  #599 (line in Coconut source)
    return pure(noContent(output))  #600 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_break)  #594 (line in Coconut source)


@_coconut_tco  #603 (line in Coconut source)
def _is_escapable(tok: Tok) -> bool:  #603 (line in Coconut source)
    if TYPE_CHECKING:  #604 (line in Coconut source)
        return (isinstance)(tok.tokType, LineEnd) or _is_ascii_symbol(tok)  #604 (line in Coconut source)
    else:  #604 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(tok.tokType, LineEnd)  #604 (line in Coconut source)
        if _coconut_tail_operand_0:  #604 (line in Coconut source)
            return _coconut_tail_operand_0  #604 (line in Coconut source)
        return _coconut_tail_call_of(_is_ascii_symbol)(tok)  #604 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_escapable)  #603 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def _is_ascii_symbol(tok: Tok) -> bool:  #607 (line in Coconut source)
    if TYPE_CHECKING:  #607 (line in Coconut source)
        return ((isinstance)(tok.tokType, Symbol) and tok.tokContents.isascii())  #608 (line in Coconut source)
    else:  #608 (line in Coconut source)
        _coconut_tail_operand_1 = (isinstance)(tok.tokType, Symbol)  #608 (line in Coconut source)
        if not _coconut_tail_operand_1:  #608 (line in Coconut source)
            return _coconut_tail_operand_1  #608 (line in Coconut source)
        return _coconut_tail_call_of(tok.tokContents.isascii)()  #608 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_ascii_symbol)  #607 (line in Coconut source)


@_coconut_tco  #612 (line in Coconut source)
def _escape(output: T.Any) -> InlineParser[T.Any]:  #612 (line in Coconut source)
    return _coconut_tail_call_of(satisfyTok(_is_escapable).__fmap__)(lambda tok: (  #613 (line in Coconut source)
        lineBreak(output)  #614 (line in Coconut source)
        if (isinstance)(tok.tokType, LineEnd)  #615 (line in Coconut source)
        else escapedChar(output, tok.tokContents)))  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escape)  #612 (line in Coconut source)


@do  #620 (line in Coconut source)
async def _autolink(output: T.Any) -> InlineParser[T.Any]:  #621 (line in Coconut source)
    target, shown = await _uri.__alt__(_email)  #622 (line in Coconut source)
    await symbol(">")  #623 (line in Coconut source)
    return pure(link(target, "", str_(output, shown)))  #624 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_autolink)  #620 (line in Coconut source)


@do  #627 (line in Coconut source)
async def _html_inline(output: T.Any, tok: Tok) -> InlineParser[T.Any]:  #628 (line in Coconut source)
    st = await getState  #629 (line in Coconut source)
    toks = await htmlTag(st.ipEnders)  #630 (line in Coconut source)
    return pure(rawInline(output, Format("html"), untokenize([tok, *toks])))  #631 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_inline)  #627 (line in Coconut source)


if TYPE_CHECKING:  #634 (line in Coconut source)
    @_coconut_tco  #634 (line in Coconut source)
    def _default_at(output: T.Any, tok: Tok) -> InlineParser[T.Any]:  #634 (line in Coconut source)
        """What a token starts, when that can be something other than itself."""  #634 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #637 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Spaces, 'Spaces', 0)  # type: _coconut_matched_fields  #637 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #640 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #641 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #646 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #653 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Spaces, _coconut.typing.cast(Spaces, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #637 (line in Coconut source)
        if _coconut.isinstance(tok, Tok) and _coconut.bool():  #637 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Tok)(tok))[0]  #637 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #637 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(Tok)(tok))[2]  #637 (line in Coconut source)
            _coconut_case_tok_0 = tok  #637 (line in Coconut source)
            return option(  #637 (line in Coconut source)
                str_(output, text), _break(output, _coconut_case_tok_0))  #638 (line in Coconut source)
        if _coconut.isinstance(tok, Tok) and _coconut.bool():  #640 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Tok)(tok))[2]  #640 (line in Coconut source)
            assert _coconut_case_item_1 == "\\"  #640 (line in Coconut source)
            return option(str_(output, "\\"), _escape(output))  #640 (line in Coconut source)
        if _coconut.isinstance(tok, Tok) and _coconut.bool():  #641 (line in Coconut source)
            _coconut_case_tok_1 = _coconut_sentinel  #641 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Tok)(tok))[2]  #641 (line in Coconut source)
            assert _coconut_case_item_2 == "`"  #641 (line in Coconut source)
            return pBacktickSpan(_coconut_case_tok_1).__fmap__(_coconut_lambda_partial(either,  #642 (line in Coconut source)
                lambda toks: str_(output, untokenize(toks)),  #643 (line in Coconut source)
                lambda toks: code(output, normalizeCodeSpan(untokenize(toks)))))  #644 (line in Coconut source)
        if _coconut.isinstance(tok, Tok) and _coconut.bool():  #646 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Tok)(tok))[2]  #646 (line in Coconut source)
            assert _coconut_case_item_3 == "&"  #646 (line in Coconut source)
            return option(  #647 (line in Coconut source)
                str_(output, "&"),  #648 (line in Coconut source)
                numEntity.__alt__(charEntity).__fmap__(  #649 (line in Coconut source)
                    lambda toks: entity(output, "&" + untokenize(toks))))  #650 (line in Coconut source)
        if _coconut.isinstance(tok, Tok) and _coconut.bool():  #653 (line in Coconut source)
            _coconut_case_tok_2 = _coconut_sentinel  #653 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Tok)(tok))[2]  #653 (line in Coconut source)
            assert _coconut_case_item_4 == "<"  #653 (line in Coconut source)
            return option(  #654 (line in Coconut source)
                str_(output, "<"), try_(_autolink(output)).__alt__(_html_inline(output, _coconut_case_tok_2)))  #655 (line in Coconut source)
        return parserZero  #657 (line in Coconut source)


else:  #634 (line in Coconut source)
    @_coconut_tco  #634 (line in Coconut source)
    @_coconut_match_params('0 output, tok', {"output": 'T.Any', "tok": 'Tok', "return": 'InlineParser[T.Any]'})  #634 (line in Coconut source)
    def _default_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #634 (line in Coconut source)
        """What a token starts, when that can be something other than itself."""  #634 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #634 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #634 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #634 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #634 (line in Coconut source)
        if not _coconut_match_check_0:  #637 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #637 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("output" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #637 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("output")  #637 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #637 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Tok):  #637 (line in Coconut source)
                    _coconut_match_set_name_output = _coconut_match_temp_3  #637 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_4  #637 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #637 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #637 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #637 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_5[2]  #637 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Spaces):  #637 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Spaces, 'Spaces', 0)  # type: _coconut_matched_fields  #637 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #637 (line in Coconut source)
                                if not _coconut_match_kwargs:  #637 (line in Coconut source)
                                    _coconut_match_check_0 = True  #637 (line in Coconut source)
            if _coconut_match_check_0:  #637 (line in Coconut source)
                output = _coconut_match_set_name_output  #637 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #637 (line in Coconut source)
                text = _coconut_match_set_name_text  #637 (line in Coconut source)

                return _coconut_tail_call_of(option)(  #637 (line in Coconut source)
                    str_(output, text), _break(output, tok))  #638 (line in Coconut source)

        if not _coconut_match_check_0:  #640 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #640 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("output" not in _coconut_match_kwargs):  #640 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_match_args[0]  #640 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #640 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Tok):  #640 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #640 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_9[2] == "\\"):  #640 (line in Coconut source)
                        if not _coconut_match_kwargs:  #640 (line in Coconut source)
                            _coconut_match_check_0 = True  #640 (line in Coconut source)
            if _coconut_match_check_0:  #640 (line in Coconut source)
                output = _coconut_match_set_name_output  #640 (line in Coconut source)

                return _coconut_tail_call_of(option)(str_(output, "\\"), _escape(output))  #640 (line in Coconut source)

        if not _coconut_match_check_0:  #641 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #641 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("output" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #641 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("output")  #641 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #641 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Tok):  #641 (line in Coconut source)
                    _coconut_match_set_name_output = _coconut_match_temp_10  #641 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_11  #641 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #641 (line in Coconut source)
                    if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_12[2] == "`"):  #641 (line in Coconut source)
                        if not _coconut_match_kwargs:  #641 (line in Coconut source)
                            _coconut_match_check_0 = True  #641 (line in Coconut source)
            if _coconut_match_check_0:  #641 (line in Coconut source)
                output = _coconut_match_set_name_output  #641 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #641 (line in Coconut source)

                return _coconut_tail_call_of(pBacktickSpan(tok).__fmap__)(_coconut_lambda_partial(either,  #642 (line in Coconut source)
                    lambda toks: str_(output, untokenize(toks)),  #643 (line in Coconut source)
                    lambda toks: code(output, normalizeCodeSpan(untokenize(toks)))))  #644 (line in Coconut source)

        if not _coconut_match_check_0:  #646 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #646 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("output" not in _coconut_match_kwargs):  #646 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_match_args[0]  #646 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #646 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Tok):  #646 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #646 (line in Coconut source)
                    if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_14[2] == "&"):  #646 (line in Coconut source)
                        if not _coconut_match_kwargs:  #646 (line in Coconut source)
                            _coconut_match_check_0 = True  #646 (line in Coconut source)
            if _coconut_match_check_0:  #646 (line in Coconut source)
                output = _coconut_match_set_name_output  #646 (line in Coconut source)

                return _coconut_tail_call_of(option)(  #647 (line in Coconut source)
                    str_(output, "&"),  #648 (line in Coconut source)
                    numEntity.__alt__(charEntity).__fmap__(  #649 (line in Coconut source)
                        lambda toks: entity(output, "&" + untokenize(toks))))  #650 (line in Coconut source)

        if not _coconut_match_check_0:  #653 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #653 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("output" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tok" in _coconut_match_kwargs)):  #653 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("output")  #653 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tok")  #653 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Tok):  #653 (line in Coconut source)
                    _coconut_match_set_name_output = _coconut_match_temp_15  #653 (line in Coconut source)
                    _coconut_match_set_name_tok = _coconut_match_temp_16  #653 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Tok, 'Tok', 3)  # type: _coconut_matched_fields  #653 (line in Coconut source)
                    if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_17[2] == "<"):  #653 (line in Coconut source)
                        if not _coconut_match_kwargs:  #653 (line in Coconut source)
                            _coconut_match_check_0 = True  #653 (line in Coconut source)
            if _coconut_match_check_0:  #653 (line in Coconut source)
                output = _coconut_match_set_name_output  #653 (line in Coconut source)
                tok = _coconut_match_set_name_tok  #653 (line in Coconut source)

                return _coconut_tail_call_of(option)(  #654 (line in Coconut source)
                    str_(output, "<"), try_(_autolink(output)).__alt__(_html_inline(output, tok)))  #655 (line in Coconut source)

        if not _coconut_match_check_0:  #657 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #657 (line in Coconut source)
            if _coconut_match_args_len == 2:  #657 (line in Coconut source)
                if not _coconut_match_kwargs:  #657 (line in Coconut source)
                    _coconut_match_check_0 = True  #657 (line in Coconut source)
            if _coconut_match_check_0:  #657 (line in Coconut source)

                return parserZero  #657 (line in Coconut source)



        if _coconut_match_check_0 is False:  #634 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _default_at', _coconut_match_args, _coconut_match_kwargs)  #634 (line in Coconut source)




@do  #660 (line in Coconut source)
async def _default_parser() -> InlineParser[T.Any]:  #661 (line in Coconut source)
    tok = await anyTok  #662 (line in Coconut source)
    st = await getState  #663 (line in Coconut source)
    if (isinstance)(tok.tokType, (WordChars, UnicodeSpace)):  #664 (line in Coconut source)
        return pure(str_(st.ipOutput, tok.tokContents))  #665 (line in Coconut source)
    if (isinstance)(tok.tokType, LineEnd):  #666 (line in Coconut source)
        return pure(softBreak(st.ipOutput))  #667 (line in Coconut source)
    return _default_at(st.ipOutput, tok)  #668 (line in Coconut source)


#: defaultInlineParser :: (Monad m, IsInline a) => InlineParser m a

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default_parser)  #660 (line in Coconut source)


defaultInlineParser: InlineParser[T.Any] = try_(_default_parser())  #672 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #672 (line in Coconut source)

#: defaultInlineParserSpec :: (Monad m, IsInline a) => InlineParserSpec m a
defaultInlineParserSpec: InlineParserSpec = startsWith([  #675 (line in Coconut source)
        WordChars(),  #677 (line in Coconut source)
        LineEnd(),  #678 (line in Coconut source)
        Spaces(),  #679 (line in Coconut source)
        UnicodeSpace(),  #680 (line in Coconut source)
        Symbol("\\"),  #681 (line in Coconut source)
        Symbol("`"),  #682 (line in Coconut source)
        Symbol("&"),  #683 (line in Coconut source)
        Symbol("<")],  #684 (line in Coconut source)
    defaultInlineParser)  #686 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #675 (line in Coconut source)


@do  #690 (line in Coconut source)
async def pBacktickSpan(tok: Tok) -> InlineParser[Either[T.List[Tok], T.List[Tok]]]:  #691 (line in Coconut source)
    """
    pBacktickSpan :: Monad m => Tok -> InlineParser m (Either [Tok] [Tok])
    -- after a first backtick (tok): the code up to as many of them, or Left
    --  the backticks themselves if there's nothing that they match
    """  #696 (line in Coconut source)
    toks = [tok, *await symbols("`")]  #697 (line in Coconut source)
    n = len(toks)  #698 (line in Coconut source)
    st = await getState  #699 (line in Coconut source)
    ends = tuple(dropwhile(_coconut_complex_partial(posLE, {1: tok.tokPos}, 2, ()), st.backtickSpans.get(n, ())))  #700 (line in Coconut source)
    await updateState(lambda st: st._replace(backtickSpans=st.backtickSpans | {n: ends[1:]}))  #701 (line in Coconut source)
    if not ends:  #702 (line in Coconut source)
        return pure(Left(toks))  #703 (line in Coconut source)
    inside = await takeWhileTok(lambda tok: posLT(tok.tokPos, ends[0]))  #704 (line in Coconut source)
    await symbols("`")  #705 (line in Coconut source)
    return pure(Right(inside))  #706 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(pBacktickSpan)  #690 (line in Coconut source)


def normalizeCodeSpan(text: str) -> str:  #709 (line in Coconut source)
    """
    normalizeCodeSpan :: Text -> Text
    -- line endings are spaces, and a space on both sides goes away
    """  #713 (line in Coconut source)
    _coconut_where_spaced_0 = text.replace("\n", " ")  #717 (line in Coconut source)


    return (  #714 (line in Coconut source)
        _coconut_where_spaced_0[1:-1] if _coconut_where_spaced_0.strip(" ") and _coconut_where_spaced_0[0] == _coconut_where_spaced_0[-1] == " " else _coconut_where_spaced_0)  #715 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizeCodeSpan)  #709 (line in Coconut source)


def _is_in_uri(tok: Tok) -> bool:  #720 (line in Coconut source)
    _coconut_case_match_to_2 = tok.tokType  #720 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #721 (line in Coconut source)
    if TYPE_CHECKING:  #721 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #721 (line in Coconut source)
    _coconut_case_match_check_2 = True  #721 (line in Coconut source)
    if _coconut_case_match_check_2:  #721 (line in Coconut source)
        _coconut_case_match_check_2 = False  #721 (line in Coconut source)
        if not _coconut_case_match_check_2:  #721 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Spaces):  #721 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_2, Spaces, 'Spaces', 0)  # type: _coconut_matched_fields  #721 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #721 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #721 (line in Coconut source)

        if not _coconut_case_match_check_2:  #721 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, LineEnd):  #721 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_2, LineEnd, 'LineEnd', 0)  # type: _coconut_matched_fields  #721 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #721 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #721 (line in Coconut source)

    if _coconut_case_match_check_2 is True:  #721 (line in Coconut source)
        return False  #721 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #722 (line in Coconut source)
        if TYPE_CHECKING:  #722 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #722 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #722 (line in Coconut source)
            c = _coconut_sentinel  #722 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Symbol):  #722 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_2, Symbol, 'Symbol', 1)  # type: _coconut_matched_fields  #722 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #722 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_20[0]  #722 (line in Coconut source)
                _coconut_case_match_check_2 = True  #722 (line in Coconut source)
        if _coconut_case_match_check_2:  #722 (line in Coconut source)
            c = _coconut_match_set_name_c  #722 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #722 (line in Coconut source)
            return c > " " and c not in "<>"  #722 (line in Coconut source)
    return True  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_in_uri)  #720 (line in Coconut source)


@lazy  #726 (line in Coconut source)
@do  #727 (line in Coconut source)
async def _uri_() -> InlineParser[(_coconut.typing.Tuple[str, str])]:  #728 (line in Coconut source)
    first = await satisfyWord(lambda word: word.isascii() and word[0].isalpha())  #729 (line in Coconut source)
    rest = await takeWhileTok(  #730 (line in Coconut source)
        lambda tok: (isinstance)(tok.tokType, WordChars) or tok.tokContents in ("+", ".", "-"))  #731 (line in Coconut source)
    scheme = untokenize([first, *rest])  #733 (line in Coconut source)
    await guard_(2 <= len(scheme) <= 32)  #734 (line in Coconut source)
    await symbol(":")  #735 (line in Coconut source)
    uri = scheme + ":" + untokenize(await takeWhileTok(_is_in_uri))  #736 (line in Coconut source)
    return pure((uri, uri))  #737 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uri_)  #726 (line in Coconut source)


_uri: InlineParser[(_coconut.typing.Tuple[str, str])] = try_(_uri_)  #740 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #740 (line in Coconut source)

_email_symbols = frozenset(".!#$%&'*+/=?^_`{|}~-]")  #742 (line in Coconut source)


@_coconut_tco  #745 (line in Coconut source)
def _is_in_email(tok: Tok) -> bool:  #745 (line in Coconut source)
    if TYPE_CHECKING:  #746 (line in Coconut source)
        return (tok.tokContents in _email_symbols  #747 (line in Coconut source)
            or (isinstance)(tok.tokType, WordChars)  #748 (line in Coconut source)
            and tok.tokContents.isascii())  #749 (line in Coconut source)
    else:  #747 (line in Coconut source)
        if tok.tokContents in _email_symbols:  #747 (line in Coconut source)
            return True  #747 (line in Coconut source)
        _coconut_tail_operand_2 = (isinstance)(tok.tokType, WordChars)  #748 (line in Coconut source)
        if not _coconut_tail_operand_2:  #749 (line in Coconut source)
            return _coconut_tail_operand_2  #749 (line in Coconut source)
        return _coconut_tail_call_of(tok.tokContents.isascii)()  #749 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_in_email)  #745 (line in Coconut source)


@lazy  #753 (line in Coconut source)
@do  #754 (line in Coconut source)
async def _domain_part() -> InlineParser[str]:  #755 (line in Coconut source)
    first = await satisfyWord(str.isascii)  #756 (line in Coconut source)
    hyphen = symbol("-").__bind__(  #757 (line in Coconut source)
        lambda tok: lookAhead(satisfyTok(lambda tok: tok.tokContents != ".")).__fmap__(const(tok)))  #758 (line in Coconut source)
    rest = await many(hyphen.__alt__(satisfyWord(str.isascii)))  #760 (line in Coconut source)
    return pure(untokenize([first, *rest]))  #761 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_domain_part)  #753 (line in Coconut source)


@lazy  #764 (line in Coconut source)
@do  #765 (line in Coconut source)
async def _email() -> InlineParser[(_coconut.typing.Tuple[str, str])]:  #766 (line in Coconut source)
    name = await takeWhileTok(_is_in_email)  #767 (line in Coconut source)
    await guard_(name)  #768 (line in Coconut source)
    await symbol("@")  #769 (line in Coconut source)
    parts = [await _domain_part, *await many(symbol(".").__bind__(lambda _: _domain_part))]  #770 (line in Coconut source)
    address = untokenize(name) + "@" + ".".join(parts)  #771 (line in Coconut source)
    return pure(("mailto:" + address, address))  #772 (line in Coconut source)


# Lists with a place in them. The lists on both sides are linked lists of
#  (first, rest) pairs, so that moving takes constant time:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_email)  #764 (line in Coconut source)


class Cursor(_coconut.NamedTuple("Cursor", [("center", '_coconut.typing.Optional[Chunk]'), ("befores", 'T.Any'), ("afters", 'T.Any')])):  #779 (line in Coconut source)
    __slots__ = ()  #779 (line in Coconut source)
    _coconut_is_data = True  #779 (line in Coconut source)
    __match_args__ = ('center', 'befores', 'afters')  #779 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #779 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #779 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #779 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #779 (line in Coconut source)
    def __eq__(self, other):  #779 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #779 (line in Coconut source)
    def __hash__(self):  #779 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #779 (line in Coconut source)
    if not TYPE_CHECKING:  #779 (line in Coconut source)
        center: _coconut.typing.Optional[Chunk]  #779 (line in Coconut source)
        befores: T.Any  #779 (line in Coconut source)
        afters: T.Any  #779 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #779 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #779 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #779 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #779 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #779 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (center, befores, afters,) = _coconut.data_field_getters(3)  #779 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #779 (line in Coconut source)

    def left(self) -> Cursor:  #780 (line in Coconut source)
        _coconut_where_after_0 = self.afters if self.center is None else (self.center, self.afters)  #786 (line in Coconut source)

        return (  #781 (line in Coconut source)
            Cursor(None, (), _coconut_where_after_0)  #782 (line in Coconut source)
            if not self.befores  #783 (line in Coconut source)
            else Cursor(self.befores[0], self.befores[1], _coconut_where_after_0))  #784 (line in Coconut source)


    def right(self) -> Cursor:  #788 (line in Coconut source)
        _coconut_where_before_0 = self.befores if self.center is None else (self.center, self.befores)  #794 (line in Coconut source)


        return (  #789 (line in Coconut source)
            Cursor(None, _coconut_where_before_0, ())  #790 (line in Coconut source)
            if not self.afters  #791 (line in Coconut source)
            else Cursor(self.afters[0], _coconut_where_before_0, self.afters[1]))  #792 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('center', 'befores', 'afters'))  #794 (line in Coconut source)

def _items(linked: T.Any) -> Chunks:  #797 (line in Coconut source)
    return [*unfold(lambda rest: rest or None, linked),]  #797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #797 (line in Coconut source)


def _linked(chunks: _coconut.typing.Iterable[Chunk], rest: T.Any=()) -> T.Any:  #800 (line in Coconut source)
    return reduce(lambda done, chunk: (chunk, done), reversed(list(chunks)), rest)  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_linked)  #800 (line in Coconut source)


def _skip_to(pos: SourcePos, chunks: T.Any) -> T.Any:  #804 (line in Coconut source)
    """The chunks from the first that isn't before pos."""  #805 (line in Coconut source)
    return next(  #806 (line in Coconut source)
        (rest  #807 (line in Coconut source)
        for rest in iterate(_coconut.operator.itemgetter((1)), chunks)  #808 (line in Coconut source)
        if not rest or not posLT(rest[0].chunkPos, pos)))  #809 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_skip_to)  #804 (line in Coconut source)


def _up_to(pos: SourcePos, chunks: T.Any) -> Chunks:  #813 (line in Coconut source)
    """The chunks before the one at pos."""  #814 (line in Coconut source)
    return list(  #815 (line in Coconut source)
        takewhile(  #816 (line in Coconut source)
            lambda chunk: not posEq(chunk.chunkPos, pos), unfold(lambda rest: rest or None, chunks)))  #817 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_up_to)  #813 (line in Coconut source)


if TYPE_CHECKING:  #822 (line in Coconut source)
    _Bottoms = _coconut.TypeAliasType("_Bottoms", 'frozendict[str, SourcePos]')  # type: _coconut.typing.TypeAlias  #822 (line in Coconut source)
else:  #822 (line in Coconut source)
    _Bottoms = _coconut_type_alias('_Bottoms', 'frozendict[str, SourcePos]', _coconut.globals())  #822 (line in Coconut source)



class DState(_coconut.NamedTuple("DState", [("leftCursor", 'Cursor'), ("rightCursor", 'Cursor'), ("stackBottoms", '_Bottoms'), ("absoluteBottom", 'SourcePos'), ("middleBalance", 'int'), ("middleHasBracket", 'bool')])):  #825 (line in Coconut source)
    __slots__ = ()  #825 (line in Coconut source)
    _coconut_is_data = True  #825 (line in Coconut source)
    __match_args__ = ('leftCursor', 'rightCursor', 'stackBottoms', 'absoluteBottom', 'middleBalance', 'middleHasBracket')  #825 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #825 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #825 (line in Coconut source)
    def __eq__(self, other):  #825 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #825 (line in Coconut source)
    def __hash__(self):  #825 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #825 (line in Coconut source)
    if not TYPE_CHECKING:  #825 (line in Coconut source)
        leftCursor: Cursor  #825 (line in Coconut source)
        rightCursor: Cursor  #825 (line in Coconut source)
        stackBottoms: _Bottoms  #825 (line in Coconut source)
        absoluteBottom: SourcePos  #825 (line in Coconut source)
        middleBalance: int  #825 (line in Coconut source)
        middleHasBracket: bool  #825 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #825 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #825 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #825 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #825 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #825 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (leftCursor, rightCursor, stackBottoms, absoluteBottom, middleBalance, middleHasBracket,) = _coconut.data_field_getters(6)  #825 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #825 (line in Coconut source)
    def __new__(cls,  #825 (line in Coconut source)
        leftCursor: Cursor,  #826 (line in Coconut source)
        rightCursor: Cursor,  #827 (line in Coconut source)
        stackBottoms: _Bottoms,  #828 (line in Coconut source)
        absoluteBottom: SourcePos,  #829 (line in Coconut source)
        middleBalance: int=0,  #830 (line in Coconut source)
        middleHasBracket: bool=False):  #831 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (leftCursor, rightCursor, stackBottoms, absoluteBottom, middleBalance, middleHasBracket))  #825 (line in Coconut source)
    if not TYPE_CHECKING:  #825 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1]}  #825 (line in Coconut source)
        _field_defaults = {"middleBalance": __new__.__defaults__[0], "middleHasBracket": __new__.__defaults__[1]}  #825 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('leftCursor', 'rightCursor', 'stackBottoms', 'absoluteBottom', 'middleBalance', 'middleHasBracket'))  #825 (line in Coconut source)


def _starting(chunks: Chunks, i: int, bottoms: _Bottoms) -> DState:  #835 (line in Coconut source)
    _coconut_where_cursor_0 = Cursor(  #837 (line in Coconut source)
        chunks[i], _linked(reversed(chunks[:i])), _linked(chunks[i + 1:]))  #838 (line in Coconut source)


    return DState(_coconut_where_cursor_0, _coconut_where_cursor_0, bottoms, chunks[i].chunkPos)  #836 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starting)  #835 (line in Coconut source)


def _finished(st: DState) -> Chunks:  #842 (line in Coconut source)
    return _items(st.rightCursor.befores)[::-1]  #842 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #842 (line in Coconut source)


def _is_delim(c: str, chunk: _coconut.typing.Optional[Chunk]) -> bool:  #845 (line in Coconut source)
    return (  #846 (line in Coconut source)
        chunk is not None  #847 (line in Coconut source)
        and (isinstance)(chunk.chunkType, Delim)  #848 (line in Coconut source)
        and T.cast(Delim, chunk.chunkType).delimType == c)  #849 (line in Coconut source)


# Emphasis:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_delim)  #845 (line in Coconut source)


@_coconut_tco  #856 (line in Coconut source)
def processEmphasis(output: T.Any, chunks: Chunks) -> Chunks:  #856 (line in Coconut source)
    """
    processEmphasis :: IsInline a => [Chunk a] -> [Chunk a]
    """  #859 (line in Coconut source)
    start = next((  #860 (line in Coconut source)
            i  #862 (line in Coconut source)
            for i, chunk in enumerate(chunks)  #863 (line in Coconut source)
            if (isinstance)(chunk.chunkType, Delim) and T.cast(  #864 (line in Coconut source)
                Delim, chunk.chunkType  #865 (line in Coconut source)
            ).delimCanOpen),  #866 (line in Coconut source)
        None)  #868 (line in Coconut source)
    if start is None:  #872 (line in Coconut source)
        return chunks  #872 (line in Coconut source)
    return _coconut_tail_call_of(_process_emphasis)(output, _starting(chunks, start, frozendict()))  #873 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(processEmphasis)  #856 (line in Coconut source)


@_coconut_tco  #877 (line in Coconut source)
def _process_emphasis(output: T.Any, st: DState) -> Chunks:  #877 (line in Coconut source)
    while True:  #877 (line in Coconut source)
        left = st.leftCursor  #878 (line in Coconut source)
        right = st.rightCursor  #879 (line in Coconut source)
        closer = right.center  #880 (line in Coconut source)
        if closer is None:  #881 (line in Coconut source)
            return _coconut_tail_call_of(_finished)(st)  #882 (line in Coconut source)
        kind = closer.chunkType  #883 (line in Coconut source)
        if not ((isinstance)(kind, Delim) and kind.delimCanClose):  #884 (line in Coconut source)
            try:  #885 (line in Coconut source)
                _coconut_tre_check_0 = _process_emphasis is _coconut_recursive_func_2  #885 (line in Coconut source)
            except _coconut.NameError:  #885 (line in Coconut source)
                _coconut_tre_check_0 = False  #885 (line in Coconut source)
            if _coconut_tre_check_0:  #885 (line in Coconut source)
                (output, st,) = (  #885 (line in Coconut source)
                    output, st._replace(leftCursor=right, rightCursor=right.right()),)  #886 (line in Coconut source)
                continue  #885 (line in Coconut source)
            else:  #885 (line in Coconut source)
                return _coconut_tail_call_of(_process_emphasis)(  #885 (line in Coconut source)
                    output, st._replace(leftCursor=right, rightCursor=right.right()))  #886 (line in Coconut source)

        n = len(closer.chunkToks)  #888 (line in Coconut source)
        # (what's below this can't open what this closes)
        bottom_key = f"{kind.delimType}{int(kind.delimCanOpen)}{n % 3}"  #890 (line in Coconut source)
        opener = left.center  #891 (line in Coconut source)
        if opener is not None and kind.delimSpec is not None and delimsMatch(opener, closer):  #892 (line in Coconut source)
            try:  #893 (line in Coconut source)
                _coconut_tre_check_0 = _process_emphasis is _coconut_recursive_func_2  #893 (line in Coconut source)
            except _coconut.NameError:  #893 (line in Coconut source)
                _coconut_tre_check_0 = False  #893 (line in Coconut source)
            if _coconut_tre_check_0:  #893 (line in Coconut source)
                (output, st,) = (  #893 (line in Coconut source)
                    output, _emphasized(output, st, opener, closer, kind.delimSpec),)  #894 (line in Coconut source)
                continue  #893 (line in Coconut source)
            else:  #893 (line in Coconut source)
                return _coconut_tail_call_of(_process_emphasis)(  #893 (line in Coconut source)
                    output, _emphasized(output, st, opener, closer, kind.delimSpec))  #894 (line in Coconut source)

        bottom = st.stackBottoms.get(bottom_key)  #896 (line in Coconut source)
        if (  #897 (line in Coconut source)
            opener is None  #898 (line in Coconut source)
            or kind.delimSpec is not None  #899 (line in Coconut source)
            and bottom is not None  #900 (line in Coconut source)
            and posLE(opener.chunkPos, bottom)):  #901 (line in Coconut source)
            try:  #903 (line in Coconut source)
                _coconut_tre_check_0 = _process_emphasis is _coconut_recursive_func_2  #903 (line in Coconut source)
            except _coconut.NameError:  #903 (line in Coconut source)
                _coconut_tre_check_0 = False  #903 (line in Coconut source)
            if _coconut_tre_check_0:  #903 (line in Coconut source)
                (output, st,) = (output, st._replace(  #903 (line in Coconut source)
                    leftCursor=right,  #904 (line in Coconut source)
                    rightCursor=right.right(),  #905 (line in Coconut source)
                    stackBottoms=st.stackBottoms | {bottom_key: closer.chunkPos}),)  #906 (line in Coconut source)
                continue  #903 (line in Coconut source)
            else:  #903 (line in Coconut source)
                return _coconut_tail_call_of(_process_emphasis)(output, st._replace(  #903 (line in Coconut source)
                    leftCursor=right,  #904 (line in Coconut source)
                    rightCursor=right.right(),  #905 (line in Coconut source)
                    stackBottoms=st.stackBottoms | {bottom_key: closer.chunkPos}))  #906 (line in Coconut source)

        if kind.delimSpec is not None:  #908 (line in Coconut source)
            try:  #909 (line in Coconut source)
                _coconut_tre_check_0 = _process_emphasis is _coconut_recursive_func_2  #909 (line in Coconut source)
            except _coconut.NameError:  #909 (line in Coconut source)
                _coconut_tre_check_0 = False  #909 (line in Coconut source)
            if _coconut_tre_check_0:  #909 (line in Coconut source)
                (output, st,) = (output, st._replace(leftCursor=left.left()),)  #909 (line in Coconut source)
                continue  #909 (line in Coconut source)
            else:  #909 (line in Coconut source)
                return _coconut_tail_call_of(_process_emphasis)(output, st._replace(leftCursor=left.left()))  #909 (line in Coconut source)

        try:  #910 (line in Coconut source)
            _coconut_tre_check_0 = _process_emphasis is _coconut_recursive_func_2  #910 (line in Coconut source)
        except _coconut.NameError:  #910 (line in Coconut source)
            _coconut_tre_check_0 = False  #910 (line in Coconut source)
        if _coconut_tre_check_0:  #910 (line in Coconut source)
            (output, st,) = (  #910 (line in Coconut source)
                output, st._replace(leftCursor=right, rightCursor=right.right()),)  #911 (line in Coconut source)
            continue  #910 (line in Coconut source)
        else:  #910 (line in Coconut source)
            return _coconut_tail_call_of(_process_emphasis)(  #910 (line in Coconut source)
                output, st._replace(leftCursor=right, rightCursor=right.right()))  #911 (line in Coconut source)
        return None  #877 (line in Coconut source)


_coconut_recursive_func_2 = _process_emphasis  #877 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_process_emphasis)  #877 (line in Coconut source)


@_coconut_tco  #915 (line in Coconut source)
def _emphasized(  #915 (line in Coconut source)
    output: T.Any,  #916 (line in Coconut source)
    st: DState,  #917 (line in Coconut source)
    opener: Chunk,  #918 (line in Coconut source)
    closer: Chunk,  #919 (line in Coconut source)
    spec: FormattingSpec  #920 (line in Coconut source)
    ) -> DState:  #921 (line in Coconut source)
    """The state after what's between two delimiters has been put together."""  #922 (line in Coconut source)
    left = st.leftCursor  #923 (line in Coconut source)
    right = st.rightCursor  #924 (line in Coconut source)
    inside = _up_to(closer.chunkPos, left.afters)  #925 (line in Coconut source)
    both = min(len(opener.chunkToks), len(closer.chunkToks))  #926 (line in Coconut source)
    construct, n = _constructor(output, spec, both)  #927 (line in Coconut source)
    at = len(opener.chunkToks) - n  #928 (line in Coconut source)
    toks = (  #929 (line in Coconut source)
        opener.chunkToks[at:]  #930 (line in Coconut source)
        + [tok for chunk in inside for tok in chunk.chunkToks]  #931 (line in Coconut source)
        + closer.chunkToks[:n])  #932 (line in Coconut source)
    made = ranged(  #934 (line in Coconut source)
        output,  #935 (line in Coconut source)
        _range(toks, incSourceColumn(closer.chunkPos, n)),  #936 (line in Coconut source)
        construct(unChunks(output, inside)))  #937 (line in Coconut source)
    cursor = Cursor(  #939 (line in Coconut source)
        Chunk(Parsed(made), opener.chunkPos, toks), (  #940 (line in Coconut source)
            opener._replace(chunkToks=opener.chunkToks[:at]), left.befores  #942 (line in Coconut source)
        ) if at else left.befores,  #943 (line in Coconut source)
        (closer._replace(chunkToks=closer.chunkToks[n:]), right.afters) if n < len(  #944 (line in Coconut source)
            closer.chunkToks  #945 (line in Coconut source)
        ) else right.afters)  #946 (line in Coconut source)
    return _coconut_tail_call_of(st._replace)(leftCursor=cursor, rightCursor=cursor.right())  #948 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_emphasized)  #915 (line in Coconut source)


if TYPE_CHECKING:  #951 (line in Coconut source)
    def _constructor(output: T.Any, spec: FormattingSpec, both: int) -> (_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], T.Any], int]):  #951 (line in Coconut source)
        """What to do with emphasized text, and how many delimiters that uses."""  #951 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #954 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #959 (line in Coconut source)
        if _coconut.isinstance(spec, FormattingSpec) and _coconut.isinstance(spec.formattingDoubleMatch, Just) and _coconut.bool():  #956 (line in Coconut source)
            _coconut_case_func_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(spec.formattingDoubleMatch))[0]  #956 (line in Coconut source)
            if both >= 2:  #957 (line in Coconut source)
                return (_coconut_case_func_0, 2)  #957 (line in Coconut source)
        if _coconut.isinstance(spec, FormattingSpec) and _coconut.isinstance(spec.formattingSingleMatch, Just) and _coconut.bool():  #959 (line in Coconut source)
            _coconut_case_func_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(spec.formattingSingleMatch))[0]  #959 (line in Coconut source)
            return (_coconut_case_func_1, 1)  #959 (line in Coconut source)
        _coconut_case_spec_0 = _coconut_sentinel  #960 (line in Coconut source)
        _coconut_where_c_0 = str_(output, _coconut_case_spec_0.formattingDelimChar)  #961 (line in Coconut source)


        return (lambda x: _joined(output, [_coconut_where_c_0, x, _coconut_where_c_0]), 1)  #960 (line in Coconut source)

else:  #951 (line in Coconut source)
    @_coconut_match_params('0 output, spec, both', {"output": 'T.Any', "spec": 'FormattingSpec', "both": 'int', "return": '(_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], T.Any], int])'})  #951 (line in Coconut source)
    def _constructor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #951 (line in Coconut source)
        """What to do with emphasized text, and how many delimiters that uses."""  #951 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #951 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #951 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #951 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #951 (line in Coconut source)
        if not _coconut_match_check_1:  #954 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #954 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("both" in _coconut_match_kwargs)):  #954 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #954 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("both")  #954 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, FormattingSpec):  #954 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_21, FormattingSpec, 'FormattingSpec', 0, ('formattingDoubleMatch',), dubstar=True)  #954 (line in Coconut source)
                    _coconut_match_set_name_both = _coconut_match_temp_22  #954 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #954 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut.getattr(_coconut_match_temp_21, 'formattingDoubleMatch', _coconut_sentinel)  #954 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut.dict((_coconut_match_temp_26, _coconut.getattr(obj, _coconut_match_temp_26)) for obj, obj_args in ((_coconut_match_temp_21, _coconut.getattr(_coconut_match_temp_21 if  #954 (line in Coconut source)
                            _coconut_is_data_type(FormattingSpec) else FormattingSpec, '__match_args__', ())),) for _coconut_match_temp_26 in obj_args[0:] if _coconut_match_temp_26 not in ('formattingDoubleMatch',))  #956 (line in Coconut source)
                        if (_coconut_match_temp_24 is not _coconut_sentinel) and (  #954 (line in Coconut source)
                            _coconut.isinstance(_coconut_match_temp_24, Just)):  #956 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut_matched_fields  #954 (line in Coconut source)
                            if _coconut_match_temp_27 is not None:  #954 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_27[0]  #954 (line in Coconut source)
                                if not _coconut_match_kwargs:  #954 (line in Coconut source)
                                    _coconut_match_check_1 = True  #954 (line in Coconut source)
            if _coconut_match_check_1:  #954 (line in Coconut source)
                func = _coconut_match_set_name_func  #954 (line in Coconut source)
                both = _coconut_match_set_name_both  #954 (line in Coconut source)
                if both >= 2:  #957 (line in Coconut source)

                    return (func, 2)  #958 (line in Coconut source)
                else:  #957 (line in Coconut source)
                    _coconut_match_check_1 = False  #954 (line in Coconut source)

        if not _coconut_match_check_1:  #959 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #959 (line in Coconut source)
            if _coconut_match_args_len == 3:  #959 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #959 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, FormattingSpec):  #959 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_match_temp_28, FormattingSpec, 'FormattingSpec', 0, ('formattingSingleMatch',), dubstar=True)  #959 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #959 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut.getattr(_coconut_match_temp_28, 'formattingSingleMatch', _coconut_sentinel)  #959 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut.dict((_coconut_match_temp_32, _coconut.getattr(obj, _coconut_match_temp_32)) for obj, obj_args in ((_coconut_match_temp_28, _coconut.getattr(_coconut_match_temp_28 if _coconut_is_data_type(FormattingSpec) else FormattingSpec, '__match_args__', ())),) for _coconut_match_temp_32 in obj_args[0:] if _coconut_match_temp_32 not in ('formattingSingleMatch',))  #959 (line in Coconut source)
                        if (_coconut_match_temp_30 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_30, Just)):  #959 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  # type: _coconut_matched_fields  #959 (line in Coconut source)
                            if _coconut_match_temp_33 is not None:  #959 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_33[0]  #959 (line in Coconut source)
                                if not _coconut_match_kwargs:  #959 (line in Coconut source)
                                    _coconut_match_check_1 = True  #959 (line in Coconut source)
            if _coconut_match_check_1:  #959 (line in Coconut source)
                func = _coconut_match_set_name_func  #959 (line in Coconut source)

                return (func, 1)  #959 (line in Coconut source)

        if not _coconut_match_check_1:  #960 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #960 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("output" not in _coconut_match_kwargs) and ("spec" not in _coconut_match_kwargs):  #960 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_match_args[0]  #960 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_args[1]  #960 (line in Coconut source)
                if not _coconut_match_kwargs:  #960 (line in Coconut source)
                    _coconut_match_check_1 = True  #960 (line in Coconut source)
            if _coconut_match_check_1:  #960 (line in Coconut source)
                output = _coconut_match_set_name_output  #960 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #960 (line in Coconut source)

                _coconut_where_c_0 = str_(output, spec.formattingDelimChar)  #961 (line in Coconut source)


                return (lambda x: _joined(output, [_coconut_where_c_0, x, _coconut_where_c_0]), 1)  #960 (line in Coconut source)


        if _coconut_match_check_1 is False:  #951 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _constructor', _coconut_match_args, _coconut_match_kwargs)  #951 (line in Coconut source)




def delimsMatch(opening: Chunk, closing: Chunk) -> bool:  #964 (line in Coconut source)
    """Whether the first of two chunks can open what the second closes."""  #965 (line in Coconut source)
    a = opening.chunkType  #966 (line in Coconut source)
    b = closing.chunkType  #967 (line in Coconut source)
    if not ((isinstance)(a, Delim) and (isinstance)(b, Delim)):  #968 (line in Coconut source)
        return False  #969 (line in Coconut source)
    ambiguous = a.delimCanOpen and a.delimCanClose or b.delimCanOpen and b.delimCanClose  #970 (line in Coconut source)
    return (  #971 (line in Coconut source)
        a.delimCanOpen  #972 (line in Coconut source)
        and b.delimCanClose  #973 (line in Coconut source)
        and a.delimType == b.delimType  #974 (line in Coconut source)
        and (  #975 (line in Coconut source)
            not ambiguous  #976 (line in Coconut source)
            or b.delimLength % 3 == 0  #977 (line in Coconut source)
            or (a.delimLength + b.delimLength) % 3 != 0)  #978 (line in Coconut source)
        and (  #980 (line in Coconut source)
            b.delimSpec is None  #981 (line in Coconut source)
            or isJust(b.delimSpec.formattingSingleMatch)  #982 (line in Coconut source)
            or isJust(b.delimSpec.formattingDoubleMatch) and min(  #983 (line in Coconut source)
                len(opening.chunkToks), len(closing.chunkToks)  #984 (line in Coconut source)
            ) >= 2)  #985 (line in Coconut source)
        and opening.chunkToks != closing.chunkToks)  #987 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delimsMatch)  #964 (line in Coconut source)


@_coconut_tco  #991 (line in Coconut source)
def unChunks(output: T.Any, chunks: Chunks) -> T.Any:  #991 (line in Coconut source)
    """What chunks are, all together: delimiters that are left over are only text."""  #992 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(output, (  #993 (line in Coconut source)
        _with_added(chunks, i, _unchunked(output, chunk)) for i,  #994 (line in Coconut source)
        chunk in enumerate(chunks)  #995 (line in Coconut source)
        if not (isinstance)(chunk.chunkType, AddAttributes)))  #996 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unChunks)  #991 (line in Coconut source)


@_coconut_tco  #1000 (line in Coconut source)
def _with_added(chunks: Chunks, i: int, x: T.Any) -> T.Any:  #1000 (line in Coconut source)
    if (i + 1 < len(chunks) and (isinstance)(chunks[i + 1].chunkType, AddAttributes)):  #1002 (line in Coconut source)
        return _coconut_tail_call_of(addAttributes)(T.cast(AddAttributes, chunks[i + 1].chunkType).added, x)  #1001 (line in Coconut source)
    return x  #1003 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_added)  #1000 (line in Coconut source)


if TYPE_CHECKING:  #1006 (line in Coconut source)
    @_coconut_tco  #1006 (line in Coconut source)
    def _unchunked(output: T.Any, chunk: Chunk) -> T.Any:  #1006 (line in Coconut source)

        if _coconut.isinstance(chunk, Chunk) and _coconut.isinstance(chunk.chunkType, Parsed) and _coconut.bool():  #1008 (line in Coconut source)
            x = chunk.chunkType.parsed  #1008 (line in Coconut source)
            return x  #1008 (line in Coconut source)
        if _coconut.isinstance(chunk, Chunk) and _coconut.isinstance(chunk.chunkType, Delim) and _coconut.bool():  #1009 (line in Coconut source)
            c = chunk.chunkType.delimType  #1009 (line in Coconut source)
            spec = chunk.chunkType.delimSpec  #1009 (line in Coconut source)
            pos = chunk.chunkPos  #1009 (line in Coconut source)
            toks = chunk.chunkToks  #1009 (line in Coconut source)
            _coconut_where_unmatched_0 = c if spec is None else spec.formattingWhenUnmatched  #1015 (line in Coconut source)
            _coconut_where_text_0 = (  #1016 (line in Coconut source)
                untokenize(toks) if _coconut_where_unmatched_0 == c else _coconut_where_unmatched_0 * len(untokenize(toks)))  #1017 (line in Coconut source)
            return ranged(  #1010 (line in Coconut source)
                output,  #1011 (line in Coconut source)
                SourceRange(((pos, incSourceColumn(pos, len(_coconut_where_text_0))),)),  #1012 (line in Coconut source)
                str_(output, _coconut_where_text_0))  #1013 (line in Coconut source)

        return noContent(output)  #1019 (line in Coconut source)


# Brackets:


else:  #1006 (line in Coconut source)
    @_coconut_tco  #1006 (line in Coconut source)
    @_coconut_match_params('2 output, chunk', {"output": 'T.Any', "chunk": 'Chunk', "return": 'T.Any'})  #1006 (line in Coconut source)
    def _unchunked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1006 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #1006 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1006 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1006 (line in Coconut source)
        if not _coconut_match_check_2:  #1008 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1008 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #1008 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Chunk):  #1008 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is Chunk and _coconut.len(_coconut_match_temp_34) == 3 else _coconut_match_data_fields(_coconut_match_temp_34, Chunk, 'Chunk', 3)  #1008 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #1008 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35[0]  #1008 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_36, Parsed):  #1008 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is Parsed and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, Parsed, 'Parsed', 1)  #1008 (line in Coconut source)
                            if _coconut_match_temp_37 is not None:  #1008 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_37[0]  #1008 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1008 (line in Coconut source)
                                    _coconut_match_check_2 = True  #1008 (line in Coconut source)
            if _coconut_match_check_2:  #1008 (line in Coconut source)
                x = _coconut_match_set_name_x  #1008 (line in Coconut source)

                return x  #1008 (line in Coconut source)

        if not _coconut_match_check_2:  #1009 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("output" not in _coconut_match_kwargs):  #1009 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_match_args[0]  #1009 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #1009 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Chunk):  #1009 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is Chunk and _coconut.len(_coconut_match_temp_38) == 3 else _coconut_match_data_fields(_coconut_match_temp_38, Chunk, 'Chunk', 3)  #1009 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #1009 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39[0]  #1009 (line in Coconut source)
                        _coconut_match_set_name_pos = _coconut_match_temp_39[1]  #1009 (line in Coconut source)
                        _coconut_match_set_name_toks = _coconut_match_temp_39[2]  #1009 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_40, Delim):  #1009 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Delim and _coconut.len(_coconut_match_temp_40) == 5 else _coconut_match_data_fields(_coconut_match_temp_40, Delim, 'Delim', 5)  #1009 (line in Coconut source)
                            if _coconut_match_temp_41 is not None:  #1009 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_41[0]  #1009 (line in Coconut source)
                                _coconut_match_set_name_spec = _coconut_match_temp_41[4]  #1009 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1009 (line in Coconut source)
                                    _coconut_match_check_2 = True  #1009 (line in Coconut source)
            if _coconut_match_check_2:  #1009 (line in Coconut source)
                output = _coconut_match_set_name_output  #1009 (line in Coconut source)
                c = _coconut_match_set_name_c  #1009 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #1009 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #1009 (line in Coconut source)
                toks = _coconut_match_set_name_toks  #1009 (line in Coconut source)

                _coconut_where_unmatched_0 = c if spec is None else spec.formattingWhenUnmatched  #1015 (line in Coconut source)
                _coconut_where_text_0 = (untokenize(toks) if _coconut_where_unmatched_0 == c else _coconut_where_unmatched_0 * len(untokenize(toks)))  #1017 (line in Coconut source)
                return _coconut_tail_call_of(ranged)(  #1010 (line in Coconut source)
                    output,  #1011 (line in Coconut source)
                    SourceRange(((pos, incSourceColumn(pos, len(_coconut_where_text_0))),)),  #1012 (line in Coconut source)
                    str_(output, _coconut_where_text_0))  #1013 (line in Coconut source)


        if not _coconut_match_check_2:  #1019 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("output" not in _coconut_match_kwargs):  #1019 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_match_args[0]  #1019 (line in Coconut source)
                if not _coconut_match_kwargs:  #1019 (line in Coconut source)
                    _coconut_match_check_2 = True  #1019 (line in Coconut source)
            if _coconut_match_check_2:  #1019 (line in Coconut source)
                output = _coconut_match_set_name_output  #1019 (line in Coconut source)

                return _coconut_tail_call_of(noContent)(output)  #1019 (line in Coconut source)






        if _coconut_match_check_2 is False:  #1006 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unchunked', _coconut_match_args, _coconut_match_kwargs)  #1006 (line in Coconut source)




@_coconut_tco  #1025 (line in Coconut source)
def processBrackets(  #1025 (line in Coconut source)
    output: T.Any,  #1026 (line in Coconut source)
    specs: _coconut.typing.Sequence[BracketedSpec],  #1027 (line in Coconut source)
    refs: ReferenceMap,  #1028 (line in Coconut source)
    chunks: Chunks,  #1029 (line in Coconut source)
    bottoms: _Bottoms  #1030 (line in Coconut source)
    ) -> Either[DState, Chunks]:  #1031 (line in Coconut source)
    """
    processBrackets :: IsInline a =>
      [BracketedSpec a] -> ReferenceMap -> [Chunk a] -> Map Text SourcePos -> Either (DState a) [Chunk a]
    -- Left if what's after a link has to be parsed again
    """  #1036 (line in Coconut source)
    start = next((i for i, chunk in enumerate(chunks) if _is_delim("[", chunk)), None)  #1037 (line in Coconut source)
    if start is None:  #1038 (line in Coconut source)
        return _coconut_tail_call_of(Right)(chunks)  #1039 (line in Coconut source)
    toks = [tok for chunk in chunks for tok in chunk.chunkToks]  #1040 (line in Coconut source)
    source = _Source(toks, {tok.tokPos: i for i, tok in enumerate(toks)})  #1041 (line in Coconut source)
    return _coconut_tail_call_of(_process_brackets)(  #1042 (line in Coconut source)
        output, specs, refs, source, _starting(chunks, start, bottoms))  #1043 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(processBrackets)  #1025 (line in Coconut source)


class _Source(_coconut.NamedTuple("_Source", [("sourceToks", 'T.List[Tok]'), ("sourceIndex", 'T.Dict[SourcePos, int]')])):  #1047 (line in Coconut source)
    """All of the tokens, and where the one at each position is."""  #1048 (line in Coconut source)


    __slots__ = ()  #1047 (line in Coconut source)
    _coconut_is_data = True  #1047 (line in Coconut source)
    __match_args__ = ('sourceToks', 'sourceIndex')  #1047 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1047 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1047 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1047 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1047 (line in Coconut source)
    def __eq__(self, other):  #1047 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1047 (line in Coconut source)
    def __hash__(self):  #1047 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1047 (line in Coconut source)
    if not TYPE_CHECKING:  #1047 (line in Coconut source)
        sourceToks: T.List[Tok]  #1047 (line in Coconut source)
        sourceIndex: T.Dict[SourcePos, int]  #1047 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1047 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1047 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1047 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1047 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1047 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sourceToks, sourceIndex,) = _coconut.data_field_getters(2)  #1047 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1047 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sourceToks', 'sourceIndex'))  #1047 (line in Coconut source)

def _bracket_number(chunk: _coconut.typing.Optional[Chunk]) -> int:  #1051 (line in Coconut source)
    return 1 if _is_delim("[", chunk) else -1 if _is_delim("]", chunk) else 0  #1052 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracket_number)  #1051 (line in Coconut source)


@_coconut_tco  #1055 (line in Coconut source)
def _process_brackets(  #1055 (line in Coconut source)
    output: T.Any,  #1056 (line in Coconut source)
    specs: _coconut.typing.Sequence[BracketedSpec],  #1057 (line in Coconut source)
    refs: ReferenceMap,  #1058 (line in Coconut source)
    source: _Source,  #1059 (line in Coconut source)
    st: DState  #1060 (line in Coconut source)
    ) -> Either[DState, Chunks]:  #1061 (line in Coconut source)
    while True:  #1055 (line in Coconut source)
        left = st.leftCursor  #1062 (line in Coconut source)
        right = st.rightCursor  #1063 (line in Coconut source)
        opener = left.center  #1064 (line in Coconut source)
        closer = right.center  #1065 (line in Coconut source)
        if closer is None:  #1066 (line in Coconut source)
            return _coconut_tail_call_of(Right)(_finished(st))  #1067 (line in Coconut source)
        if opener is None or posLT(opener.chunkPos, st.absoluteBottom):  #1068 (line in Coconut source)
            after = right.right()  #1069 (line in Coconut source)
            try:  #1070 (line in Coconut source)
                _coconut_tre_check_0 = _process_brackets is _coconut_recursive_func_3  #1070 (line in Coconut source)
            except _coconut.NameError:  #1070 (line in Coconut source)
                _coconut_tre_check_0 = False  #1070 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #1070 (line in Coconut source)
                (output, specs, refs, source, st,) = (  #1070 (line in Coconut source)
                    output,  #1071 (line in Coconut source)
                    specs,  #1072 (line in Coconut source)
                    refs,  #1073 (line in Coconut source)
                    source,  #1074 (line in Coconut source)
                    DState(after, after, st.stackBottoms, closer.chunkPos),)  #1075 (line in Coconut source)
                continue  #1070 (line in Coconut source)
            else:  #1070 (line in Coconut source)
                return _coconut_tail_call_of(_process_brackets)(  #1070 (line in Coconut source)
                    output,  #1071 (line in Coconut source)
                    specs,  #1072 (line in Coconut source)
                    refs,  #1073 (line in Coconut source)
                    source,  #1074 (line in Coconut source)
                    DState(after, after, st.stackBottoms, closer.chunkPos))  #1075 (line in Coconut source)

        if _is_delim("]", closer):  #1077 (line in Coconut source)
            if not _is_delim("[", opener):  #1078 (line in Coconut source)
                try:  #1079 (line in Coconut source)
                    _coconut_tre_check_0 = _process_brackets is _coconut_recursive_func_3  #1079 (line in Coconut source)
                except _coconut.NameError:  #1079 (line in Coconut source)
                    _coconut_tre_check_0 = False  #1079 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #1079 (line in Coconut source)
                    (output, specs, refs, source, st,) = (output, specs, refs, source, st._replace(  #1079 (line in Coconut source)
                        leftCursor=left.left(),  #1080 (line in Coconut source)
                        middleBalance=st.middleBalance + _bracket_number(opener),  #1081 (line in Coconut source)
                        middleHasBracket=st.middleHasBracket or _bracket_number(opener) != 0),)  #1082 (line in Coconut source)
                    continue  #1079 (line in Coconut source)
                else:  #1079 (line in Coconut source)
                    return _coconut_tail_call_of(_process_brackets)(output, specs, refs, source, st._replace(  #1079 (line in Coconut source)
                        leftCursor=left.left(),  #1080 (line in Coconut source)
                        middleBalance=st.middleBalance + _bracket_number(opener),  #1081 (line in Coconut source)
                        middleHasBracket=st.middleHasBracket or _bracket_number(opener) != 0))  #1082 (line in Coconut source)

            if st.middleBalance != 0:  #1084 (line in Coconut source)
                try:  #1085 (line in Coconut source)
                    _coconut_tre_check_0 = _process_brackets is _coconut_recursive_func_3  #1085 (line in Coconut source)
                except _coconut.NameError:  #1085 (line in Coconut source)
                    _coconut_tre_check_0 = False  #1085 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #1085 (line in Coconut source)
                    (output, specs, refs, source, st,) = (output, specs, refs, source, st._replace(  #1085 (line in Coconut source)
                        leftCursor=left.left(),  #1086 (line in Coconut source)
                        middleBalance=st.middleBalance + 1,  #1087 (line in Coconut source)
                        middleHasBracket=True),)  #1088 (line in Coconut source)
                    continue  #1085 (line in Coconut source)
                else:  #1085 (line in Coconut source)
                    return _coconut_tail_call_of(_process_brackets)(output, specs, refs, source, st._replace(  #1085 (line in Coconut source)
                        leftCursor=left.left(),  #1086 (line in Coconut source)
                        middleBalance=st.middleBalance + 1,  #1087 (line in Coconut source)
                        middleHasBracket=True))  #1088 (line in Coconut source)

            _coconut_case_match_to_3 = _bracketed(output, specs, refs, source, st, opener, closer)  #1090 (line in Coconut source)
            _coconut_case_match_check_3 = False  # type: _coconut.bool  #1091 (line in Coconut source)
            if TYPE_CHECKING:  #1091 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #1091 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_sentinel  #1091 (line in Coconut source)
                new = _coconut_sentinel  #1091 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Just):  #1091 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #1091 (line in Coconut source)
                if _coconut_match_temp_42 is not None:  #1091 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42[0]  #1091 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_43) == 2) and (_coconut_match_temp_43[1] is True):  #1091 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut_match_temp_43[0]  #1091 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #1091 (line in Coconut source)
            if _coconut_case_match_check_3:  #1091 (line in Coconut source)
                new = _coconut_match_set_name_new  #1091 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #1091 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((new, True))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1091 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #1091 (line in Coconut source)
                return _coconut_tail_call_of(Left)(new)  #1092 (line in Coconut source)
            if _coconut_case_match_check_3 is False:  #1093 (line in Coconut source)
                if TYPE_CHECKING:  #1093 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #1093 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_sentinel  #1093 (line in Coconut source)
                    new = _coconut_sentinel  #1093 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Just):  #1093 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #1093 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #1093 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_44[0]  #1093 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list) or _coconut.isinstance(_coconut_match_temp_45, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_45) == 2):  #1093 (line in Coconut source)
                            _coconut_match_set_name_new = _coconut_match_temp_45[0]  #1093 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #1093 (line in Coconut source)
                if _coconut_case_match_check_3:  #1093 (line in Coconut source)
                    new = _coconut_match_set_name_new  #1093 (line in Coconut source)
                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_45, _coconut.str_like_types)):  #1093 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((new, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1093 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #1093 (line in Coconut source)
                    try:  #1094 (line in Coconut source)
                        _coconut_tre_check_0 = _process_brackets is _coconut_recursive_func_3  #1094 (line in Coconut source)
                    except _coconut.NameError:  #1094 (line in Coconut source)
                        _coconut_tre_check_0 = False  #1094 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #1094 (line in Coconut source)
                        (output, specs, refs, source, st,) = (output, specs, refs, source, new,)  #1094 (line in Coconut source)
                        continue  #1094 (line in Coconut source)
                    else:  #1094 (line in Coconut source)
                        return _coconut_tail_call_of(_process_brackets)(output, specs, refs, source, new)  #1094 (line in Coconut source)

            if _coconut_case_match_check_3 is False:  #1095 (line in Coconut source)
                # (brackets that aren't anything)
                try:  #1097 (line in Coconut source)
                    _coconut_tre_check_0 = _process_brackets is _coconut_recursive_func_3  #1097 (line in Coconut source)
                except _coconut.NameError:  #1097 (line in Coconut source)
                    _coconut_tre_check_0 = False  #1097 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #1097 (line in Coconut source)
                    (output, specs, refs, source, st,) = (output, specs, refs, source, st._replace(  #1097 (line in Coconut source)
                        leftCursor=left.left(),  #1098 (line in Coconut source)
                        rightCursor=_fix_single_quote(right.right()),  #1099 (line in Coconut source)
                        middleHasBracket=True),)  #1100 (line in Coconut source)
                    continue  #1097 (line in Coconut source)
                else:  #1097 (line in Coconut source)
                    return _coconut_tail_call_of(_process_brackets)(output, specs, refs, source, st._replace(  #1097 (line in Coconut source)
                        leftCursor=left.left(),  #1098 (line in Coconut source)
                        rightCursor=_fix_single_quote(right.right()),  #1099 (line in Coconut source)
                        middleHasBracket=True))  #1100 (line in Coconut source)

        if _is_delim("[", closer):  #1102 (line in Coconut source)
            try:  #1103 (line in Coconut source)
                _coconut_tre_check_0 = _process_brackets is _coconut_recursive_func_3  #1103 (line in Coconut source)
            except _coconut.NameError:  #1103 (line in Coconut source)
                _coconut_tre_check_0 = False  #1103 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #1103 (line in Coconut source)
                (output, specs, refs, source, st,) = (output, specs, refs, source, st._replace(  #1103 (line in Coconut source)
                    leftCursor=right,  #1104 (line in Coconut source)
                    rightCursor=right.right(),  #1105 (line in Coconut source)
                    middleBalance=0,  #1106 (line in Coconut source)
                    middleHasBracket=False),)  #1107 (line in Coconut source)
                continue  #1103 (line in Coconut source)
            else:  #1103 (line in Coconut source)
                return _coconut_tail_call_of(_process_brackets)(output, specs, refs, source, st._replace(  #1103 (line in Coconut source)
                    leftCursor=right,  #1104 (line in Coconut source)
                    rightCursor=right.right(),  #1105 (line in Coconut source)
                    middleBalance=0,  #1106 (line in Coconut source)
                    middleHasBracket=False))  #1107 (line in Coconut source)

        try:  #1109 (line in Coconut source)
            _coconut_tre_check_0 = _process_brackets is _coconut_recursive_func_3  #1109 (line in Coconut source)
        except _coconut.NameError:  #1109 (line in Coconut source)
            _coconut_tre_check_0 = False  #1109 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #1109 (line in Coconut source)
            (output, specs, refs, source, st,) = (  #1109 (line in Coconut source)
                output, specs, refs, source, st._replace(rightCursor=right.right()),)  #1110 (line in Coconut source)
            continue  #1109 (line in Coconut source)
        else:  #1109 (line in Coconut source)
            return _coconut_tail_call_of(_process_brackets)(  #1109 (line in Coconut source)
                output, specs, refs, source, st._replace(rightCursor=right.right()))  #1110 (line in Coconut source)
        return None  #1055 (line in Coconut source)


_coconut_recursive_func_3 = _process_brackets  #1055 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_process_brackets)  #1055 (line in Coconut source)


@_coconut_tco  #1114 (line in Coconut source)
def _bracketed(  #1114 (line in Coconut source)
    output: T.Any,  #1115 (line in Coconut source)
    specs: _coconut.typing.Sequence[BracketedSpec],  #1116 (line in Coconut source)
    refs: ReferenceMap,  #1117 (line in Coconut source)
    source: _Source,  #1118 (line in Coconut source)
    st: DState,  #1119 (line in Coconut source)
    opener: Chunk,  #1120 (line in Coconut source)
    closer: Chunk  #1121 (line in Coconut source)
    ) -> Maybe[(_coconut.typing.Tuple[DState, bool])]:  #1122 (line in Coconut source)
    """
    The state after the brackets of a link (or something like that), and
    whether that ended in the middle of a chunk. Nothing if they're not one.
    """  #1126 (line in Coconut source)
    left = st.leftCursor  #1127 (line in Coconut source)
    right = st.rightCursor  #1128 (line in Coconut source)
    toks = source.sourceToks  #1129 (line in Coconut source)
    open_at = source.sourceIndex[opener.chunkPos]  #1130 (line in Coconut source)
    close_at = source.sourceIndex[closer.chunkPos]  #1131 (line in Coconut source)
    text = (  #1132 (line in Coconut source)
        ""  #1133 (line in Coconut source)
        if st.middleHasBracket or close_at - open_at > 1000  #1134 (line in Coconut source)
        else untokenize(toks[open_at + 1:close_at]))  #1135 (line in Coconut source)
    before: _coconut.typing.Optional[Chunk] = left.befores[0] if left.befores else None  #1137 (line in Coconut source)

    @_coconut_tco  #1139 (line in Coconut source)
    def is_possible(spec: BracketedSpec) -> bool:  #1139 (line in Coconut source)
        bottom = st.stackBottoms.get(spec.bracketedName)  #1140 (line in Coconut source)
        if TYPE_CHECKING:  #1141 (line in Coconut source)
            return (bottom is None or posLT(bottom, opener.chunkPos)) and (  #1141 (line in Coconut source)
                maybe(  #1142 (line in Coconut source)
                    True,  #1143 (line in Coconut source)
                    lambda c: _is_delim(c, before) and len(T.cast(Chunk, before).chunkToks) == 1,  #1144 (line in Coconut source)
                    spec.bracketedPrefix))  #1145 (line in Coconut source)
        else:  #1141 (line in Coconut source)
            if not (bottom is None):  #1141 (line in Coconut source)
                _coconut_tail_operand_3 = posLT(bottom, opener.chunkPos)  #1141 (line in Coconut source)
                if not _coconut_tail_operand_3:  #1141 (line in Coconut source)
                    return _coconut_tail_operand_3  #1141 (line in Coconut source)
            return _coconut_tail_call_of(maybe)(True,  #1142 (line in Coconut source)
                    lambda c: _is_delim(c, before) and len(T.cast(Chunk, before).chunkToks) == 1,  #1144 (line in Coconut source)
                    spec.bracketedPrefix)  #1145 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_possible, None, lambda: {"BracketedSpec": lambda: BracketedSpec, "bool": lambda: bool})  #1139 (line in Coconut source)


    ending: Parsec[(_coconut.typing.Tuple[BracketedSpec, _coconut.typing.Callable[[T.Any], T.Any]])] = choice([  #1149 (line in Coconut source)
        spec.bracketedSuffix(refs, text if len(text) <= 999 else "").__fmap__(_coconut_partial((_coconut_comma_op), spec))  #1150 (line in Coconut source)
        for spec in specs  #1151 (line in Coconut source)
        if is_possible(spec)])  #1152 (line in Coconut source)
    # (from the middle of the tokens, since copying the rest of them for each bracket would take long)
    after = close_at + 1  #1155 (line in Coconut source)
    _coconut_case_match_to_4 = _parse(ending, after, _State(toks, 0, incSourceColumn(closer.chunkPos, 1), after, ()), ())  #1156 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #1157 (line in Coconut source)
    if TYPE_CHECKING:  #1157 (line in Coconut source)
        _coconut_match_set_name_spec = _coconut_sentinel  #1157 (line in Coconut source)
        _coconut_match_set_name_construct = _coconut_sentinel  #1157 (line in Coconut source)
        _coconut_match_set_name_stop = _coconut_sentinel  #1157 (line in Coconut source)
        _coconut_match_set_name_there = _coconut_sentinel  #1157 (line in Coconut source)
        spec = _coconut_sentinel  #1157 (line in Coconut source)
        construct = _coconut_sentinel  #1157 (line in Coconut source)
        stop = _coconut_sentinel  #1157 (line in Coconut source)
        there = _coconut_sentinel  #1157 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, _Ok):  #1157 (line in Coconut source)
        _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_4, _Ok, '_Ok', 4)  # type: _coconut_matched_fields  #1157 (line in Coconut source)
        if _coconut_match_temp_46 is not None:  #1157 (line in Coconut source)
            _coconut_match_temp_47 = _coconut_match_temp_46[0]  #1157 (line in Coconut source)
            _coconut_match_set_name_stop = _coconut_match_temp_46[1]  #1157 (line in Coconut source)
            _coconut_match_set_name_there = _coconut_match_temp_46[2]  #1157 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 2):  #1157 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_temp_47[0]  #1157 (line in Coconut source)
                _coconut_match_set_name_construct = _coconut_match_temp_47[1]  #1157 (line in Coconut source)
                _coconut_case_match_check_4 = True  #1157 (line in Coconut source)
    if _coconut_case_match_check_4:  #1157 (line in Coconut source)
        spec = _coconut_match_set_name_spec  #1157 (line in Coconut source)
        construct = _coconut_match_set_name_construct  #1157 (line in Coconut source)
        stop = _coconut_match_set_name_stop  #1157 (line in Coconut source)
        there = _coconut_match_set_name_there  #1157 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #1157 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case _Ok((spec, construct), stop, there, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1157 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #1157 (line in Coconut source)
        has_prefix = isJust(spec.bracketedPrefix)  #1158 (line in Coconut source)
        start = left.left() if has_prefix else left  #1159 (line in Coconut source)
        first = T.cast(Chunk, before) if has_prefix else opener  #1160 (line in Coconut source)
        end = there.pos  #1161 (line in Coconut source)
        used = toks[source.sourceIndex[first.chunkPos]:stop]  #1162 (line in Coconut source)
        made = ranged(  #1163 (line in Coconut source)
            output,  #1164 (line in Coconut source)
            _range(used, end),  #1165 (line in Coconut source)
            construct(  #1166 (line in Coconut source)
                unChunks(  #1167 (line in Coconut source)
                    output,  #1168 (line in Coconut source)
                    processEmphasis(output, _up_to(closer.chunkPos, left.afters)))))  #1169 (line in Coconut source)
        made_chunk = Chunk(Parsed(made), first.chunkPos, used)  #1173 (line in Coconut source)
        rest = _skip_to(end, right.afters)  #1174 (line in Coconut source)
        # (the rest of a chunk that the link ended in)
        missing = toks[  #1176 (line in Coconut source)
            stop:source.sourceIndex[rest[0].chunkPos] if rest else len(toks)]  #1177 (line in Coconut source)
        to_come = (  #1179 (line in Coconut source)
            (Chunk(Parsed(noContent(output)), end, missing), rest)  #1180 (line in Coconut source)
            if missing  #1181 (line in Coconut source)
            else rest)  #1182 (line in Coconut source)
        inside_done = st._replace(middleBalance=0, middleHasBracket=False)  #1184 (line in Coconut source)
        if not to_come:  #1185 (line in Coconut source)
            return _coconut_tail_call_of(Just)((  #1186 (line in Coconut source)
                    inside_done._replace(  #1188 (line in Coconut source)
                        rightCursor=Cursor(None, (made_chunk, start.befores), ())),  #1189 (line in Coconut source)
                    False))  #1191 (line in Coconut source)
        return _coconut_tail_call_of(Just)((inside_done._replace(  #1194 (line in Coconut source)
            leftCursor=Cursor(made_chunk, start.befores, to_come),  #1195 (line in Coconut source)
            rightCursor=_fix_single_quote(  #1196 (line in Coconut source)
                Cursor(to_come[0], (made_chunk, start.befores), to_come[1])),  #1197 (line in Coconut source)
            stackBottoms=(  #1199 (line in Coconut source)
                st.stackBottoms if spec.bracketedNests  #1200 (line in Coconut source)
                else st.stackBottoms | {spec.bracketedName: opener.chunkPos})),  #1201 (line in Coconut source)
            bool(missing)))  #1203 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #1204 (line in Coconut source)
        return nothing  #1205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracketed)  #1114 (line in Coconut source)


if TYPE_CHECKING:  #1208 (line in Coconut source)
    def _fix_single_quote(cursor: Cursor) -> Cursor:  #1208 (line in Coconut source)
        """A "'" after "]" is an apostrophe."""  #1208 (line in Coconut source)

        if _coconut.isinstance(cursor, Cursor) and _coconut.isinstance(cursor.center, Chunk) and _coconut.isinstance(cursor.center.chunkType, Delim) and cursor.center.chunkType.delimType == "'" and _coconut.bool():  #1211 (line in Coconut source)
            rest = _coconut_sentinel  #1211 (line in Coconut source)
            pos = cursor.center.chunkPos  #1211 (line in Coconut source)
            toks = cursor.center.chunkToks  #1211 (line in Coconut source)
            befores = cursor.befores  #1211 (line in Coconut source)
            afters = cursor.afters  #1211 (line in Coconut source)
            return Cursor(Chunk(Delim("'", False, *rest), pos, toks), befores, afters)  #1212 (line in Coconut source)
        return cursor  #1213 (line in Coconut source)


# Links:


#: defaultFormattingSpecs :: IsInline il => [FormattingSpec il]
else:  #1208 (line in Coconut source)
    @_coconut_match_params('0 cursor', {"cursor": 'Cursor', "return": 'Cursor'})  #1208 (line in Coconut source)
    def _fix_single_quote(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1208 (line in Coconut source)
        """A "'" after "]" is an apostrophe."""  #1208 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #1208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1208 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1208 (line in Coconut source)
        if not _coconut_match_check_3:  #1211 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1211 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #1211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Cursor):  #1211 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is Cursor and _coconut.len(_coconut_match_temp_48) == 3 else _coconut_match_data_fields(_coconut_match_temp_48, Cursor, 'Cursor', 3)  #1211 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #1211 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_49[0]  #1211 (line in Coconut source)
                        _coconut_match_set_name_befores = _coconut_match_temp_49[1]  #1211 (line in Coconut source)
                        _coconut_match_set_name_afters = _coconut_match_temp_49[2]  #1211 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_50, Chunk):  #1211 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is Chunk and _coconut.len(_coconut_match_temp_50) == 3 else _coconut_match_data_fields(_coconut_match_temp_50, Chunk, 'Chunk', 3)  #1211 (line in Coconut source)
                            if _coconut_match_temp_51 is not None:  #1211 (line in Coconut source)
                                _coconut_match_temp_52 = _coconut_match_temp_51[0]  #1211 (line in Coconut source)
                                _coconut_match_set_name_pos = _coconut_match_temp_51[1]  #1211 (line in Coconut source)
                                _coconut_match_set_name_toks = _coconut_match_temp_51[2]  #1211 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_52, Delim):  #1211 (line in Coconut source)
                                    _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_52, Delim, 'Delim', 2, star=True)  #1211 (line in Coconut source)
                                    if (_coconut_match_temp_53 is not None) and (_coconut_match_temp_53[0] == "'"):  #1211 (line in Coconut source)
                                        _coconut_match_set_name_rest = _coconut_match_temp_53[2:]  #1211 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #1211 (line in Coconut source)
                                            _coconut_match_check_3 = True  #1211 (line in Coconut source)
            if _coconut_match_check_3:  #1211 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #1211 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #1211 (line in Coconut source)
                toks = _coconut_match_set_name_toks  #1211 (line in Coconut source)
                befores = _coconut_match_set_name_befores  #1211 (line in Coconut source)
                afters = _coconut_match_set_name_afters  #1211 (line in Coconut source)

                return Cursor(Chunk(Delim("'", False, *rest), pos, toks), befores, afters)  #1212 (line in Coconut source)

        if not _coconut_match_check_3:  #1213 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cursor" in _coconut_match_kwargs)):  #1213 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cursor")  #1213 (line in Coconut source)
                _coconut_match_set_name_cursor = _coconut_match_temp_54  #1213 (line in Coconut source)
                if not _coconut_match_kwargs:  #1213 (line in Coconut source)
                    _coconut_match_check_3 = True  #1213 (line in Coconut source)
            if _coconut_match_check_3:  #1213 (line in Coconut source)
                cursor = _coconut_match_set_name_cursor  #1213 (line in Coconut source)

                return cursor  #1213 (line in Coconut source)







        if _coconut_match_check_3 is False:  #1208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fix_single_quote', _coconut_match_args, _coconut_match_kwargs)  #1208 (line in Coconut source)




defaultFormattingSpecs: T.List[FormattingSpec] = [  #1220 (line in Coconut source)
    FormattingSpec("*", True, False, Just(emph), Just(strong), "*"),  #1221 (line in Coconut source)
    FormattingSpec("_", False, False, Just(emph), Just(strong), "_")]  #1222 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1220 (line in Coconut source)


@_coconut_tco  #1226 (line in Coconut source)
def _suffix(  #1226 (line in Coconut source)
    make: _coconut.typing.Callable[[str, str, T.Any], T.Any],  #1227 (line in Coconut source)
    refs: ReferenceMap,  #1228 (line in Coconut source)
    text: str  #1229 (line in Coconut source)
    ) -> Parsec[_coconut.typing.Callable[[T.Any], T.Any]]:  #1230 (line in Coconut source)
    return _coconut_tail_call_of(pLink(refs, text).__fmap__)(lambda info:  #1231 (line in Coconut source)
        (lambda x: addAttributes(  #1232 (line in Coconut source)
            info.linkAttributes, make(info.linkDestination, info.linkTitle, x))))  #1233 (line in Coconut source)


#: linkSpec :: IsInline il => BracketedSpec il
#: -- links aren't inside of other links
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_suffix)  #1226 (line in Coconut source)


linkSpec = BracketedSpec("Link", False, nothing, Just(")"), _coconut_partial(_suffix, link))  #1240 (line in Coconut source)

#: imageSpec :: IsInline il => BracketedSpec il
imageSpec = BracketedSpec("Image", True, Just("!"), Just(")"), _coconut_partial(_suffix, image))  #1243 (line in Coconut source)

#: defaultBracketedSpecs :: IsInline il => [BracketedSpec il]
defaultBracketedSpecs: T.List[BracketedSpec] = [imageSpec, linkSpec]  #1246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1246 (line in Coconut source)


@_coconut_tco  #1249 (line in Coconut source)
def pLink(refs: ReferenceMap, text: str) -> Parsec[LinkInfo]:  #1249 (line in Coconut source)
    """
    pLink :: ReferenceMap -> Text -> Parsec [Tok] s LinkInfo
    -- what comes after the "]" of a link whose text this is
    """  #1253 (line in Coconut source)
    return _coconut_tail_call_of(_inline_link.__alt__)(_reference_link(refs, text))  #1254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pLink)  #1249 (line in Coconut source)


@lazy  #1257 (line in Coconut source)
@do  #1258 (line in Coconut source)
async def _inline_link_() -> Parsec[LinkInfo]:  #1259 (line in Coconut source)
    await symbol("(")  #1260 (line in Coconut source)
    await optional(whitespace)  #1261 (line in Coconut source)
    target = await pLinkDestination  #1262 (line in Coconut source)
    title = await option(  #1263 (line in Coconut source)
        "", try_(whitespace.__bind__(lambda _: pLinkTitle)).__fmap__(unEntity))  #1264 (line in Coconut source)
    await optional(whitespace)  #1266 (line in Coconut source)
    await symbol(")")  #1267 (line in Coconut source)
    return pure(LinkInfo(untokenize(target), title))  #1268 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inline_link_)  #1257 (line in Coconut source)


_inline_link: Parsec[LinkInfo] = try_(_inline_link_)  #1271 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1271 (line in Coconut source)


@do  #1274 (line in Coconut source)
async def _reference_link(refs: ReferenceMap, text: str) -> Parsec[LinkInfo]:  #1275 (line in Coconut source)
    name = await option(text, pLinkLabel)  #1276 (line in Coconut source)
    found = lookupReference(LinkInfo, name or text, refs)  #1277 (line in Coconut source)
    return maybe(parserZero, pure, found)  #1278 (line in Coconut source)


#: pEscapedSymbol :: Monad m => ParsecT [Tok] s m Tok
#: -- a backslash and a symbol of ASCII's are that symbol

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reference_link)  #1274 (line in Coconut source)


pEscapedSymbol: Parsec[Tok] = symbol("\\").__bind__(  #1283 (line in Coconut source)
    lambda tok: option(tok, satisfyTok(_is_ascii_symbol)))  #1284 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1283 (line in Coconut source)

#: pEscaped :: Monad m => ParsecT [Tok] s m Tok
#: -- also with the end of a line
pEscaped: Parsec[Tok] = symbol("\\").__bind__(  #1289 (line in Coconut source)
    lambda tok: option(tok, satisfyTok(_is_escapable)))  #1290 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1289 (line in Coconut source)


@lazy  #1294 (line in Coconut source)
@do  #1295 (line in Coconut source)
async def _angle_destination() -> Parsec[T.List[Tok]]:  #1296 (line in Coconut source)
    await symbol("<")  #1297 (line in Coconut source)
    toks = await many(choice([  #1298 (line in Coconut source)
        satisfyTok(  #1299 (line in Coconut source)
            lambda tok: tok.tokContents not in (  #1300 (line in Coconut source)
                "<", ">", "\\", "&"  #1301 (line in Coconut source)
            ) and not (isinstance)(tok.tokType, LineEnd)),  #1302 (line in Coconut source)
        pEscaped,  #1304 (line in Coconut source)
        pEntity,  #1305 (line in Coconut source)
        symbol("&")]))  #1306 (line in Coconut source)
    await symbol(">")  #1308 (line in Coconut source)
    return pure(toks)  #1309 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_angle_destination)  #1294 (line in Coconut source)


def _is_in_destination(tok: Tok) -> bool:  #1312 (line in Coconut source)
    _coconut_case_match_to_5 = tok.tokType  #1312 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1313 (line in Coconut source)
    if TYPE_CHECKING:  #1313 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1313 (line in Coconut source)
        _coconut_match_set_name_c = _coconut_sentinel  #1313 (line in Coconut source)
        c = _coconut_sentinel  #1313 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Symbol):  #1313 (line in Coconut source)
        _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_5, Symbol, 'Symbol', 1)  # type: _coconut_matched_fields  #1313 (line in Coconut source)
        if _coconut_match_temp_55 is not None:  #1313 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_55[0]  #1313 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1313 (line in Coconut source)
    if _coconut_case_match_check_5:  #1313 (line in Coconut source)
        c = _coconut_match_set_name_c  #1313 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1313 (line in Coconut source)
        return c >= " " and c != "\x7f"  #1313 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1314 (line in Coconut source)
        if TYPE_CHECKING:  #1314 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1314 (line in Coconut source)
        _coconut_case_match_check_5 = True  #1314 (line in Coconut source)
        if _coconut_case_match_check_5:  #1314 (line in Coconut source)
            _coconut_case_match_check_5 = False  #1314 (line in Coconut source)
            if not _coconut_case_match_check_5:  #1314 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_5, Spaces):  #1314 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_5, Spaces, 'Spaces', 0)  # type: _coconut_matched_fields  #1314 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #1314 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #1314 (line in Coconut source)

            if not _coconut_case_match_check_5:  #1314 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_5, LineEnd):  #1314 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_case_match_to_5, LineEnd, 'LineEnd', 0)  # type: _coconut_matched_fields  #1314 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #1314 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #1314 (line in Coconut source)

        if _coconut_case_match_check_5 is True:  #1314 (line in Coconut source)
            return False  #1314 (line in Coconut source)
    return True  #1315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_in_destination)  #1312 (line in Coconut source)


@do  #1318 (line in Coconut source)
async def _destination(parens: int, done: T.Any) -> Parsec[T.List[Tok]]:  #1319 (line in Coconut source)
    """The rest of a destination, inside this many parentheses. (done has its tokens so far, with the last first.)"""  #1320 (line in Coconut source)
    await guard_(parens <= 32)  #1321 (line in Coconut source)
    tok = await option(None, pEntity.__alt__(satisfyTok(  #1322 (line in Coconut source)
        lambda tok: _is_in_destination(tok) and not (parens == 0 and tok.tokContents == ")"))))  #1323 (line in Coconut source)
    if tok is None:  #1325 (line in Coconut source)
        await guard_(parens == 0)  #1326 (line in Coconut source)
        return pure([*unfold(lambda rest: rest or None, done),][::-1])  #1327 (line in Coconut source)
    if (isinstance)(tok.tokType, WordChars):  #1328 (line in Coconut source)
        return _destination(parens, (tok, done))  #1329 (line in Coconut source)
    if tok.tokContents == "\\":  #1330 (line in Coconut source)
        escaped = await option(tok, satisfyTok(_is_ascii_symbol))  #1331 (line in Coconut source)
        return _destination(parens, (escaped, done))  #1332 (line in Coconut source)
    return _destination(  #1333 (line in Coconut source)
        parens + (tok.tokContents == "(") - (tok.tokContents == ")"), (tok, done))  #1334 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_destination)  #1318 (line in Coconut source)


@lazy  #1338 (line in Coconut source)
@do  #1339 (line in Coconut source)
async def _normal_destination() -> Parsec[T.List[Tok]]:  #1340 (line in Coconut source)
    toks = await _destination(0, ())  #1341 (line in Coconut source)
    if not toks:  #1342 (line in Coconut source)
        await lookAhead(symbol(")"))  #1343 (line in Coconut source)
    return pure(toks)  #1344 (line in Coconut source)


#: pLinkDestination :: Monad m => ParsecT [Tok] s m [Tok]

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normal_destination)  #1338 (line in Coconut source)


pLinkDestination: Parsec[T.List[Tok]] = _angle_destination.__alt__(_normal_destination)  #1348 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1348 (line in Coconut source)


@_coconut_tco  #1351 (line in Coconut source)
def _in_between(opening: str, closing: str) -> Parsec[T.List[Tok]]:  #1351 (line in Coconut source)
    @do  #1352 (line in Coconut source)
    async def inside() -> Parsec[T.List[Tok]]:  #1353 (line in Coconut source)
        await symbol(opening)  #1354 (line in Coconut source)
        toks = await many(  #1355 (line in Coconut source)
            pEscapedSymbol.__alt__(  #1356 (line in Coconut source)
                satisfyTok(lambda tok: tok.tokContents not in (opening, closing))))  #1357 (line in Coconut source)
        await symbol(closing)  #1360 (line in Coconut source)
        return pure(toks)  #1361 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inside, None, lambda: {"Parsec": lambda: Parsec, "T": lambda: T, "Tok": lambda: Tok})  #1352 (line in Coconut source)


    return _coconut_tail_call_of(try_)(inside())  #1363 (line in Coconut source)


#: pLinkTitle :: Monad m => ParsecT [Tok] s m [Tok]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_between)  #1351 (line in Coconut source)


pLinkTitle: Parsec[T.List[Tok]] = choice(  #1367 (line in Coconut source)
    [_in_between('"', '"'), _in_between("'", "'"), _in_between("(", ")")])  #1368 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1367 (line in Coconut source)


@lazy  #1372 (line in Coconut source)
@do  #1373 (line in Coconut source)
async def _label() -> Parsec[str]:  #1374 (line in Coconut source)
    await symbol("[")  #1375 (line in Coconut source)
    _, toks = await withRaw(  #1376 (line in Coconut source)
        many(pEscaped.__alt__(satisfyTok(lambda tok: tok.tokContents not in ("]", "[")))))  #1377 (line in Coconut source)
    await symbol("]")  #1379 (line in Coconut source)
    text = untokenize(toks)  #1380 (line in Coconut source)
    await guard_(len(text) <= 999)  #1381 (line in Coconut source)
    return pure(text)  #1382 (line in Coconut source)


#: pLinkLabel :: Monad m => ParsecT [Tok] s m Text

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label)  #1372 (line in Coconut source)


pLinkLabel: Parsec[str] = try_(_label)  #1386 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1386 (line in Coconut source)


__all__ = [  #1389 (line in Coconut source)
    "FormattingSpec",  #1390 (line in Coconut source)
    "BracketedSpec",  #1391 (line in Coconut source)
    "InlineParserSpec",  #1392 (line in Coconut source)
    "anyTokenStart",  #1393 (line in Coconut source)
    "startsWith",  #1394 (line in Coconut source)
    "IPState",  #1395 (line in Coconut source)
    "getOutput",  #1396 (line in Coconut source)
    "getReferenceMap",  #1397 (line in Coconut source)
    "getPrecedingTokType",  #1398 (line in Coconut source)
    "ChunkType",  #1399 (line in Coconut source)
    "Chunk",  #1400 (line in Coconut source)
    "mkInlineParser",  #1401 (line in Coconut source)
    "withAttributes",  #1402 (line in Coconut source)
    "defaultInlineParser",  #1403 (line in Coconut source)
    "defaultInlineParserSpec",  #1404 (line in Coconut source)
    "pBacktickSpan",  #1405 (line in Coconut source)
    "normalizeCodeSpan",  #1406 (line in Coconut source)
    "Cursor",  #1407 (line in Coconut source)
    "DState",  #1408 (line in Coconut source)
    "processEmphasis",  #1409 (line in Coconut source)
    "delimsMatch",  #1410 (line in Coconut source)
    "unChunks",  #1411 (line in Coconut source)
    "processBrackets",  #1412 (line in Coconut source)
    "defaultFormattingSpecs",  #1413 (line in Coconut source)
    "linkSpec",  #1414 (line in Coconut source)
    "imageSpec",  #1415 (line in Coconut source)
    "defaultBracketedSpecs",  #1416 (line in Coconut source)
    "pLink",  #1417 (line in Coconut source)
    "pEscapedSymbol",  #1418 (line in Coconut source)
    "pEscaped",  #1419 (line in Coconut source)
    "pLinkDestination",  #1420 (line in Coconut source)
    "pLinkTitle",  #1421 (line in Coconut source)
    "pLinkLabel",  #1422 (line in Coconut source)
    "InlineParser",  #1423 (line in Coconut source)
    "Chunks",  #1424 (line in Coconut source)
    "Delim",  #1425 (line in Coconut source)
    "Parsed",  #1426 (line in Coconut source)
    "AddAttributes"]  #1427 (line in Coconut source)
