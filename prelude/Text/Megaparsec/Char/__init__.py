#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x59ca31b6

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Text/Megaparsec/Char/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Megaparsec.Char: parsers of characters.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Unit  #7 (line in Coconut source)
from prelude.Data.Char import GeneralCategory  #8 (line in Coconut source)
from prelude.Data.Char import generalCategory  #8 (line in Coconut source)
from prelude.Data.Char import isAlpha  #8 (line in Coconut source)
from prelude.Data.Char import isAlphaNum  #8 (line in Coconut source)
from prelude.Data.Char import isAscii  #8 (line in Coconut source)
from prelude.Data.Char import isControl  #8 (line in Coconut source)
from prelude.Data.Char import isDigit  #8 (line in Coconut source)
from prelude.Data.Char import isHexDigit  #8 (line in Coconut source)
from prelude.Data.Char import isLatin1  #8 (line in Coconut source)
from prelude.Data.Char import isLower  #8 (line in Coconut source)
from prelude.Data.Char import isMark  #8 (line in Coconut source)
from prelude.Data.Char import isNumber  #8 (line in Coconut source)
from prelude.Data.Char import isOctDigit  #8 (line in Coconut source)
from prelude.Data.Char import isPrint  #8 (line in Coconut source)
from prelude.Data.Char import isPunctuation  #8 (line in Coconut source)
from prelude.Data.Char import isSeparator  #8 (line in Coconut source)
from prelude.Data.Char import isSpace  #8 (line in Coconut source)
from prelude.Data.Char import isSymbol  #8 (line in Coconut source)
from prelude.Data.Char import isUpper  #8 (line in Coconut source)
from prelude.Data.Char import toLower  #8 (line in Coconut source)
from prelude.Data.Char import toTitle  #8 (line in Coconut source)
from prelude.Data.Char import toUpper  #8 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #32 (line in Coconut source)
from prelude.Text.Megaparsec import chunk  #32 (line in Coconut source)
from prelude.Text.Megaparsec import choice  #32 (line in Coconut source)
from prelude.Text.Megaparsec import label  #32 (line in Coconut source)
from prelude.Text.Megaparsec import satisfy  #32 (line in Coconut source)
from prelude.Text.Megaparsec import single  #32 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhileP  #32 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhile1P  #32 (line in Coconut source)
from prelude.Text.Megaparsec import tokens  #32 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def char(c: str) -> Parsec[str]:  #45 (line in Coconut source)
    """
    char :: MonadParsec e s m => Char -> m Char
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(single)(c)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #45 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def char_(c: str) -> Parsec[str]:  #52 (line in Coconut source)
    """
    char' :: MonadParsec e s m => Char -> m Char
    -- c in any case; gives the character that was there
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(choice)(map(char, (toLower(c), toUpper(c), toTitle(c))))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char_)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def string(s: str) -> Parsec[str]:  #60 (line in Coconut source)
    """
    string :: MonadParsec e s m => String -> m String
    -- never consumes input if it fails, so it doesn't need try_ (it's chunk)
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(chunk)(s)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def string_(s: str) -> Parsec[str]:  #68 (line in Coconut source)
    """
    string' :: MonadParsec e s m => String -> m String
    -- s in any case; gives the text that was there
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(tokens)(lambda x, y: x.casefold() == y.casefold(), s)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string_)  #68 (line in Coconut source)


newline: Parsec[str] = char("\n")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
crlf: Parsec[str] = string("\r\n")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)

#: eol :: MonadParsec e s m => m String
#: -- either of them
eol: Parsec[str] = label("end of line", newline.__alt__(crlf))  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
tab: Parsec[str] = char("\t")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


def _isHSpace(c: str) -> bool:  #85 (line in Coconut source)
    return isSpace(c) and c not in "\n\r"  #85 (line in Coconut source)


#: space :: MonadParsec e s m => m ()
#: -- skips zero or more white space characters (space1 needs at least one,
#: --  and hspace and hspace1 stay on the same line)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isHSpace)  #85 (line in Coconut source)


space: Parsec[Unit] = takeWhileP(Just("white space"), isSpace).__fmap__(const(()))  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
hspace: Parsec[Unit] = takeWhileP(Just("white space"), _isHSpace).__fmap__(const(()))  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)
space1: Parsec[Unit] = takeWhile1P(Just("white space"), isSpace).__fmap__(const(()))  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
hspace1: Parsec[Unit] = takeWhile1P(Just("white space"), _isHSpace).__fmap__(const(()))  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)

controlChar: Parsec[str] = label("control character", satisfy(isControl))  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
spaceChar: Parsec[str] = label("white space", satisfy(isSpace))  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
upperChar: Parsec[str] = label("uppercase letter", satisfy(isUpper))  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)
lowerChar: Parsec[str] = label("lowercase letter", satisfy(isLower))  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)
letterChar: Parsec[str] = label("letter", satisfy(isAlpha))  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
alphaNumChar: Parsec[str] = label("alphanumeric character", satisfy(isAlphaNum))  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)
printChar: Parsec[str] = label("printable character", satisfy(isPrint))  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)
digitChar: Parsec[str] = label("digit", satisfy(isDigit))  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)
binDigitChar: Parsec[str] = label("binary digit", satisfy(((lambda _: _ in "01") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in "01"))))  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)
octDigitChar: Parsec[str] = label("octal digit", satisfy(isOctDigit))  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)
hexDigitChar: Parsec[str] = label("hexadecimal digit", satisfy(isHexDigit))  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)
markChar: Parsec[str] = label("mark character", satisfy(isMark))  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)
numberChar: Parsec[str] = label("numeric character", satisfy(isNumber))  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)
punctuationChar: Parsec[str] = label("punctuation", satisfy(isPunctuation))  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)
symbolChar: Parsec[str] = label("symbol", satisfy(isSymbol))  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)
separatorChar: Parsec[str] = label("separator", satisfy(isSeparator))  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)
asciiChar: Parsec[str] = label("ASCII character", satisfy(isAscii))  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)
latin1Char: Parsec[str] = label("Latin-1 character", satisfy(isLatin1))  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def charCategory(category: GeneralCategory) -> Parsec[str]:  #116 (line in Coconut source)
    """
    charCategory :: MonadParsec e s m => GeneralCategory -> m Char
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(label)(categoryName(category), satisfy(lambda c: generalCategory(c) == category))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charCategory)  #116 (line in Coconut source)


def categoryName(category: GeneralCategory) -> str:  #123 (line in Coconut source)
    """
    categoryName :: GeneralCategory -> String
    """  #126 (line in Coconut source)
    return _category_names[type(category).__name__]  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(categoryName)  #123 (line in Coconut source)


_category_names: T.Dict[str, str] = {  #130 (line in Coconut source)
    "UppercaseLetter": "uppercase letter",  #131 (line in Coconut source)
    "LowercaseLetter": "lowercase letter",  #132 (line in Coconut source)
    "TitlecaseLetter": "titlecase letter",  #133 (line in Coconut source)
    "ModifierLetter": "modifier letter",  #134 (line in Coconut source)
    "OtherLetter": "other letter",  #135 (line in Coconut source)
    "NonSpacingMark": "non-spacing mark",  #136 (line in Coconut source)
    "SpacingCombiningMark": "spacing combining mark",  #137 (line in Coconut source)
    "EnclosingMark": "enclosing mark",  #138 (line in Coconut source)
    "DecimalNumber": "decimal number character",  #139 (line in Coconut source)
    "LetterNumber": "letter number character",  #140 (line in Coconut source)
    "OtherNumber": "other number character",  #141 (line in Coconut source)
    "ConnectorPunctuation": "connector punctuation",  #142 (line in Coconut source)
    "DashPunctuation": "dash punctuation",  #143 (line in Coconut source)
    "OpenPunctuation": "open punctuation",  #144 (line in Coconut source)
    "ClosePunctuation": "close punctuation",  #145 (line in Coconut source)
    "InitialQuote": "initial quote",  #146 (line in Coconut source)
    "FinalQuote": "final quote",  #147 (line in Coconut source)
    "OtherPunctuation": "other punctuation",  #148 (line in Coconut source)
    "MathSymbol": "math symbol",  #149 (line in Coconut source)
    "CurrencySymbol": "currency symbol",  #150 (line in Coconut source)
    "ModifierSymbol": "modifier symbol",  #151 (line in Coconut source)
    "OtherSymbol": "other symbol",  #152 (line in Coconut source)
    "Space": "white space",  #153 (line in Coconut source)
    "LineSeparator": "line separator",  #154 (line in Coconut source)
    "ParagraphSeparator": "paragraph separator",  #155 (line in Coconut source)
    "Control": "control character",  #156 (line in Coconut source)
    "Format": "format character",  #157 (line in Coconut source)
    "Surrogate": "surrogate character",  #158 (line in Coconut source)
    "PrivateUse": "private-use Unicode character",  #159 (line in Coconut source)
    "NotAssigned": "non-assigned Unicode character"}  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)


__all__ = [  #164 (line in Coconut source)
    "char",  #165 (line in Coconut source)
    "char_",  #166 (line in Coconut source)
    "string",  #167 (line in Coconut source)
    "string_",  #168 (line in Coconut source)
    "newline",  #169 (line in Coconut source)
    "crlf",  #170 (line in Coconut source)
    "eol",  #171 (line in Coconut source)
    "tab",  #172 (line in Coconut source)
    "space",  #173 (line in Coconut source)
    "hspace",  #174 (line in Coconut source)
    "space1",  #175 (line in Coconut source)
    "hspace1",  #176 (line in Coconut source)
    "controlChar",  #177 (line in Coconut source)
    "spaceChar",  #178 (line in Coconut source)
    "upperChar",  #179 (line in Coconut source)
    "lowerChar",  #180 (line in Coconut source)
    "letterChar",  #181 (line in Coconut source)
    "alphaNumChar",  #182 (line in Coconut source)
    "printChar",  #183 (line in Coconut source)
    "digitChar",  #184 (line in Coconut source)
    "binDigitChar",  #185 (line in Coconut source)
    "octDigitChar",  #186 (line in Coconut source)
    "hexDigitChar",  #187 (line in Coconut source)
    "markChar",  #188 (line in Coconut source)
    "numberChar",  #189 (line in Coconut source)
    "punctuationChar",  #190 (line in Coconut source)
    "symbolChar",  #191 (line in Coconut source)
    "separatorChar",  #192 (line in Coconut source)
    "asciiChar",  #193 (line in Coconut source)
    "latin1Char",  #194 (line in Coconut source)
    "charCategory",  #195 (line in Coconut source)
    "categoryName"]  #196 (line in Coconut source)
