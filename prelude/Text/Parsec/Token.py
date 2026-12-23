#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3aa9d02a

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Text/Parsec/Token.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Parsec.Token: lexers built from a language definition.

makeTokenParser(languageDef) gives a GenTokenParser whose fields are
lexeme parsers (each skips the white space and comments after it) for
the language's identifiers, reserved words, operators, literals, and
punctuation:

    from prelude.Text.Parsec import parse
    from prelude.Text.Parsec.Language import haskellDef
    from prelude.Text.Parsec.Token import makeTokenParser

    lexer = makeTokenParser(haskellDef)
    parse(lexer.whiteSpace *> lexer.parens(lexer.commaSep(lexer.integer)), "", "( 1, -2 {- two -}, 3 )")
    # Right([1, -2, 3])

Character and string literals understand Haskell's escapes, except the
ASCII control-code names (like \\NUL); naturalOrFloat returns Left(an int)
or Right(a float).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #22 (line in Coconut source)

from prelude.base.classes import pure  #24 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.base.types import Left  #25 (line in Coconut source)
from prelude.base.types import Right  #25 (line in Coconut source)
from prelude.base.show import show  #26 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #27 (line in Coconut source)
from prelude.Text.Parsec import asParsec  #27 (line in Coconut source)
from prelude.Text.Parsec import lazy  #27 (line in Coconut source)
from prelude.Text.Parsec import satisfy  #27 (line in Coconut source)
from prelude.Text.Parsec import char  #27 (line in Coconut source)
from prelude.Text.Parsec import string  #27 (line in Coconut source)
from prelude.Text.Parsec import oneOf  #27 (line in Coconut source)
from prelude.Text.Parsec import noneOf  #27 (line in Coconut source)
from prelude.Text.Parsec import digit  #27 (line in Coconut source)
from prelude.Text.Parsec import hexDigit  #27 (line in Coconut source)
from prelude.Text.Parsec import octDigit  #27 (line in Coconut source)
from prelude.Text.Parsec import many  #27 (line in Coconut source)
from prelude.Text.Parsec import many1  #27 (line in Coconut source)
from prelude.Text.Parsec import skipMany  #27 (line in Coconut source)
from prelude.Text.Parsec import skipMany1  #27 (line in Coconut source)
from prelude.Text.Parsec import try_  #27 (line in Coconut source)
from prelude.Text.Parsec import label  #27 (line in Coconut source)
from prelude.Text.Parsec import unexpected  #27 (line in Coconut source)
from prelude.Text.Parsec import notFollowedBy  #27 (line in Coconut source)
from prelude.Text.Parsec import between  #27 (line in Coconut source)
from prelude.Text.Parsec import sepBy  #27 (line in Coconut source)
from prelude.Text.Parsec import sepBy1  #27 (line in Coconut source)
from prelude.Text.Parsec import option  #27 (line in Coconut source)
from prelude.Text.Parsec import choice  #27 (line in Coconut source)


class LanguageDef(_coconut.typing.NamedTuple("LanguageDef", [("commentStart", 'str'), ("commentEnd", 'str'), ("commentLine", 'str'), ("nestedComments", 'bool'), ("identStart", 'T.Any'), ("identLetter", 'T.Any'), ("opStart", 'T.Any'), ("opLetter", 'T.Any'), ("reservedNames", '_coconut.typing.Sequence[str]'), ("reservedOpNames", '_coconut.typing.Sequence[str]'), ("caseSensitive", 'bool')])):  #55 (line in Coconut source)
    """
    data GenLanguageDef s u m = LanguageDef {
        commentStart, commentEnd, commentLine :: String,
        nestedComments :: Bool,
        identStart, identLetter, opStart, opLetter :: ParsecT s u m Char,
        reservedNames, reservedOpNames :: [String],
        caseSensitive :: Bool}
    -- (an empty comment string means the language has no such comments)
    """  #76 (line in Coconut source)


    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('commentStart', 'commentEnd', 'commentLine', 'nestedComments', 'identStart', 'identLetter', 'opStart', 'opLetter', 'reservedNames', 'reservedOpNames', 'caseSensitive')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        commentStart: str  #55 (line in Coconut source)
        commentEnd: str  #55 (line in Coconut source)
        commentLine: str  #55 (line in Coconut source)
        nestedComments: bool  #55 (line in Coconut source)
        identStart: T.Any  #55 (line in Coconut source)
        identLetter: T.Any  #55 (line in Coconut source)
        opStart: T.Any  #55 (line in Coconut source)
        opLetter: T.Any  #55 (line in Coconut source)
        reservedNames: _coconut.typing.Sequence[str]  #55 (line in Coconut source)
        reservedOpNames: _coconut.typing.Sequence[str]  #55 (line in Coconut source)
        caseSensitive: bool  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (commentStart, commentEnd, commentLine, nestedComments, identStart, identLetter, opStart, opLetter, reservedNames, reservedOpNames, caseSensitive,) = _coconut.data_field_getters(11)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    def __new__(cls,  #55 (line in Coconut source)
        commentStart: str="",  #56 (line in Coconut source)
        commentEnd: str="",  #57 (line in Coconut source)
        commentLine: str="",  #58 (line in Coconut source)
        nestedComments: bool=True,  #59 (line in Coconut source)
        identStart: T.Any=None,  #60 (line in Coconut source)
        identLetter: T.Any=None,  #61 (line in Coconut source)
        opStart: T.Any=None,  #62 (line in Coconut source)
        opLetter: T.Any=None,  #63 (line in Coconut source)
        reservedNames: _coconut.typing.Sequence[str]=(),  #64 (line in Coconut source)
        reservedOpNames: _coconut.typing.Sequence[str]=(),  #65 (line in Coconut source)
        caseSensitive: bool=True):  #66 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (commentStart, commentEnd, commentLine, nestedComments, identStart, identLetter, opStart, opLetter, reservedNames, reservedOpNames, caseSensitive))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #55 (line in Coconut source)
        _field_defaults = {"commentStart": __new__.__defaults__[0], "commentEnd": __new__.__defaults__[1], "commentLine": __new__.__defaults__[2], "nestedComments": __new__.__defaults__[3], "identStart": __new__.__defaults__[4], "identLetter": __new__.__defaults__[5], "opStart": __new__.__defaults__[6], "opLetter": __new__.__defaults__[7], "reservedNames": __new__.__defaults__[8], "reservedOpNames": __new__.__defaults__[9], "caseSensitive": __new__.__defaults__[10]}  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('commentStart', 'commentEnd', 'commentLine', 'nestedComments', 'identStart', 'identLetter', 'opStart', 'opLetter', 'reservedNames', 'reservedOpNames', 'caseSensitive'))  #55 (line in Coconut source)

GenLanguageDef = LanguageDef  #79 (line in Coconut source)


class GenTokenParser(_coconut.typing.NamedTuple("GenTokenParser", [("identifier", 'Parsec'), ("reserved", '_coconut.typing.Callable[[str], Parsec]'), ("operator", 'Parsec'), ("reservedOp", '_coconut.typing.Callable[[str], Parsec]'), ("charLiteral", 'Parsec'), ("stringLiteral", 'Parsec'), ("natural", 'Parsec'), ("integer", 'Parsec'), ("float", 'Parsec'), ("naturalOrFloat", 'Parsec'), ("decimal", 'Parsec'), ("hexadecimal", 'Parsec'), ("octal", 'Parsec'), ("symbol", '_coconut.typing.Callable[[str], Parsec]'), ("lexeme", '_coconut.typing.Callable[[T.Any], Parsec]'), ("whiteSpace", 'Parsec'), ("parens", '_coconut.typing.Callable[[T.Any], Parsec]'), ("braces", '_coconut.typing.Callable[[T.Any], Parsec]'), ("angles", '_coconut.typing.Callable[[T.Any], Parsec]'), ("brackets", '_coconut.typing.Callable[[T.Any], Parsec]'), ("squares", '_coconut.typing.Callable[[T.Any], Parsec]'), ("semi", 'Parsec'), ("comma", 'Parsec'), ("colon", 'Parsec'), ("dot", 'Parsec'), ("semiSep", '_coconut.typing.Callable[[T.Any], Parsec]'), ("semiSep1", '_coconut.typing.Callable[[T.Any], Parsec]'), ("commaSep", '_coconut.typing.Callable[[T.Any], Parsec]'), ("commaSep1", '_coconut.typing.Callable[[T.Any], Parsec]')])):  #82 (line in Coconut source)
    """
    data GenTokenParser s u m = TokenParser {identifier :: ParsecT s u m String, ...}
    -- the lexers makeTokenParser builds (the ones taking a parser or a
    --  string are functions)
    """  #117 (line in Coconut source)


    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('identifier', 'reserved', 'operator', 'reservedOp', 'charLiteral', 'stringLiteral', 'natural', 'integer', 'float', 'naturalOrFloat', 'decimal', 'hexadecimal', 'octal', 'symbol', 'lexeme', 'whiteSpace', 'parens', 'braces', 'angles', 'brackets', 'squares', 'semi', 'comma', 'colon', 'dot', 'semiSep', 'semiSep1', 'commaSep', 'commaSep1')  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        identifier: Parsec  #82 (line in Coconut source)
        reserved: _coconut.typing.Callable[[str], Parsec]  #82 (line in Coconut source)
        operator: Parsec  #82 (line in Coconut source)
        reservedOp: _coconut.typing.Callable[[str], Parsec]  #82 (line in Coconut source)
        charLiteral: Parsec  #82 (line in Coconut source)
        stringLiteral: Parsec  #82 (line in Coconut source)
        natural: Parsec  #82 (line in Coconut source)
        integer: Parsec  #82 (line in Coconut source)
        float: Parsec  #82 (line in Coconut source)
        naturalOrFloat: Parsec  #82 (line in Coconut source)
        decimal: Parsec  #82 (line in Coconut source)
        hexadecimal: Parsec  #82 (line in Coconut source)
        octal: Parsec  #82 (line in Coconut source)
        symbol: _coconut.typing.Callable[[str], Parsec]  #82 (line in Coconut source)
        lexeme: _coconut.typing.Callable[[T.Any], Parsec]  #82 (line in Coconut source)
        whiteSpace: Parsec  #82 (line in Coconut source)
        parens: _coconut.typing.Callable[[T.Any], Parsec]  #82 (line in Coconut source)
        braces: _coconut.typing.Callable[[T.Any], Parsec]  #82 (line in Coconut source)
        angles: _coconut.typing.Callable[[T.Any], Parsec]  #82 (line in Coconut source)
        brackets: _coconut.typing.Callable[[T.Any], Parsec]  #82 (line in Coconut source)
        squares: _coconut.typing.Callable[[T.Any], Parsec]  #82 (line in Coconut source)
        semi: Parsec  #82 (line in Coconut source)
        comma: Parsec  #82 (line in Coconut source)
        colon: Parsec  #82 (line in Coconut source)
        dot: Parsec  #82 (line in Coconut source)
        semiSep: _coconut.typing.Callable[[T.Any], Parsec]  #82 (line in Coconut source)
        semiSep1: _coconut.typing.Callable[[T.Any], Parsec]  #82 (line in Coconut source)
        commaSep: _coconut.typing.Callable[[T.Any], Parsec]  #82 (line in Coconut source)
        commaSep1: _coconut.typing.Callable[[T.Any], Parsec]  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (identifier, reserved, operator, reservedOp, charLiteral, stringLiteral, natural, integer, float, naturalOrFloat, decimal, hexadecimal, octal, symbol, lexeme, whiteSpace, parens, braces, angles, brackets, squares, semi, comma, colon, dot, semiSep, semiSep1, commaSep, commaSep1,) = _coconut.data_field_getters(29)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('identifier', 'reserved', 'operator', 'reservedOp', 'charLiteral', 'stringLiteral', 'natural', 'integer', 'float', 'naturalOrFloat', 'decimal', 'hexadecimal', 'octal', 'symbol', 'lexeme', 'whiteSpace', 'parens', 'braces', 'angles', 'brackets', 'squares', 'semi', 'comma', 'colon', 'dot', 'semiSep', 'semiSep1', 'commaSep', 'commaSep1'))  #82 (line in Coconut source)

TokenParser = GenTokenParser  #120 (line in Coconut source)


# Small combinators (on Parsec values, which have no operators of their own):


@_coconut_tco  #126 (line in Coconut source)
def _then(p: T.Any, q: T.Any) -> Parsec:  #126 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(const(q))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #126 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _keep(p: T.Any, q: T.Any) -> Parsec:  #129 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: _then(q, _pure(x)))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep)  #129 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _alt(p: T.Any, q: T.Any) -> Parsec:  #132 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #132 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _map(func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> Parsec:  #135 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__fmap__)(func)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #135 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _bind(p: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Parsec:  #138 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(func)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bind)  #138 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _pure(x: T.Any) -> Parsec:  #141 (line in Coconut source)
    return _coconut_tail_call_of(asParsec)(pure(x))  #141 (line in Coconut source)


#: succeeds with () without consuming input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pure)  #141 (line in Coconut source)


_unit: Parsec = _pure(())  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _join(p: T.Any) -> Parsec:  #148 (line in Coconut source)
    return _coconut_tail_call_of(_map)("".join, p)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_join)  #148 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _cons_str(p: T.Any, rest: T.Any) -> Parsec:  #151 (line in Coconut source)
# c <- p; cs <- rest; return (c : cs), as a str
    return _coconut_tail_call_of(_bind)(p, lambda c: _map(lambda cs: c + "".join(cs), rest))  #153 (line in Coconut source)


# Numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_str)  #151 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _number(base: int, digit_parser: Parsec) -> Parsec:  #159 (line in Coconut source)
    return _coconut_tail_call_of(_map)(lambda ds: int("".join(ds), base), many1(digit_parser))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #159 (line in Coconut source)


_decimal: Parsec = _number(10, digit)  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)
_hexadecimal: Parsec = _then(oneOf("xX"), _number(16, hexDigit))  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)
_octal: Parsec = _then(oneOf("oO"), _number(8, octDigit))  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)

#: 0x1F, 0o17, 017 (a decimal with a leading zero), or 0
_zero_number: Parsec = label(_then(char("0"), choice([_hexadecimal, _octal, _decimal, _pure(0)])), "")  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)
_nat: Parsec = (_alt)(_zero_number, _decimal)  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)

_sign: Parsec = choice([  #171 (line in Coconut source)
    _then(char("-"), _pure(lambda n: -n)),  #172 (line in Coconut source)
    _then(char("+"), _pure(ident)),  #173 (line in Coconut source)
    _pure(ident)])  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)

_fraction: Parsec = label(_then(char("."), _map(lambda ds: "." + "".join(ds), label(many1(digit), "fraction"))), "fraction")  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)

_exponent: Parsec = label(  #179 (line in Coconut source)
    _then(oneOf("eE"), _bind(_sign, lambda f: _map(lambda e: "e" + str(f(e)), label(_decimal, "exponent")))),  #180 (line in Coconut source)
    "exponent")  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _fract_exponent(n: int) -> Parsec:  #185 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(  #186 (line in Coconut source)
        _bind(_fraction, lambda fract: _map(lambda expo: float(str(n) + fract + expo), option("", _exponent))),  #187 (line in Coconut source)
        _map(lambda expo: float(str(n) + expo), _exponent))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fract_exponent)  #185 (line in Coconut source)


_floating: Parsec = _bind(_decimal, _fract_exponent)  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)
_decimal_float: Parsec = _bind(_decimal, lambda n: option(Left(n), _map(Right, _fract_exponent(n))))  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)
_zero_num_float: Parsec = choice([  #194 (line in Coconut source)
    _map(Left, (_alt)(_hexadecimal, _octal)),  #195 (line in Coconut source)
    _decimal_float,  #196 (line in Coconut source)
    _map(Right, _fract_exponent(0)),  #197 (line in Coconut source)
    _pure(Left(0))])  #198 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)
_nat_float: Parsec = (_alt)(_then(char("0"), _zero_num_float), _decimal_float)  #200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #200 (line in Coconut source)


# Character and string literals:

_escapes: T.Dict[str, str] = {  #205 (line in Coconut source)
    "a": "\a", "b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t", "v": "\v", "\\": "\\", '"': '"', "'": "'"}  #206 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)

_char_esc: Parsec = _map(_escapes.__getitem__, oneOf("".join(_escapes)))  #209 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)
_char_num: Parsec = _map(  #210 (line in Coconut source)
    chr, choice([_decimal, _then(char("x"), _number(16, hexDigit)), _then(char("o"), _number(8, octDigit))]))  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #210 (line in Coconut source)
_char_control: Parsec = _then(char("^"), _map(lambda c: chr(ord(c) - ord("A") + 1), satisfy(lambda c: "A" <= c <= "_")))  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)
_escape_code: Parsec = label(choice([_char_esc, _char_num, _char_control]), "escape code")  #214 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)

_char_letter: Parsec = satisfy(lambda c: c != "'" and c != "\\" and c > "\x1a")  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #216 (line in Coconut source)
_char_escape: Parsec = _then(char("\\"), _escape_code)  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)
_character_char: Parsec = label((_alt)(_char_letter, _char_escape), "literal character")  #218 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #218 (line in Coconut source)

_string_letter: Parsec = satisfy(lambda c: c != '"' and c != "\\" and c > "\x1a")  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #220 (line in Coconut source)
#: a gap (backslash, white space, backslash) or \& stands for no character
_escape_gap: Parsec = _then(many1(satisfy(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace")))), label(char("\\"), "end of string gap"))  #222 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #222 (line in Coconut source)
_escape_empty: Parsec = char("&")  #223 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #223 (line in Coconut source)
_string_escape: Parsec = _then(  #224 (line in Coconut source)
    char("\\"),  #225 (line in Coconut source)
    choice([_then(_escape_gap, _pure(nothing)), _then(_escape_empty, _pure(nothing)), _map(Just, _escape_code)]))  #226 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #224 (line in Coconut source)
_string_char: Parsec = label((_alt)(_map(Just, _string_letter), _string_escape), "string character")  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)


def _string_from_chars(chars: T.List[T.Any]) -> str:  #231 (line in Coconut source)
    return "".join((c.x for c in chars if (isinstance)(c, Just)))  #232 (line in Coconut source)


# The token parser:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string_from_chars)  #231 (line in Coconut source)


def makeTokenParser(lang: LanguageDef) -> GenTokenParser:  #238 (line in Coconut source)
    """
    makeTokenParser :: GenLanguageDef s u m -> GenTokenParser s u m
    """  #241 (line in Coconut source)
    ident_letter = asParsec(lang.identLetter)  #242 (line in Coconut source)
    op_letter = asParsec(lang.opLetter)  #243 (line in Coconut source)

# white space and comments
    simple_space = skipMany1(satisfy(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace"))))  #246 (line in Coconut source)
    one_line_comment = _then(try_(string(lang.commentLine)), skipMany(satisfy(((lambda _: _ != "\n") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != "\n")))))  #247 (line in Coconut source)
    start_end = "".join(dict.fromkeys(lang.commentEnd + lang.commentStart))  #248 (line in Coconut source)
    in_comment: Parsec = lazy(lambda: in_comment_multi if lang.nestedComments else in_comment_single)  #249 (line in Coconut source)
    multi_line_comment = _then(try_(string(lang.commentStart)), in_comment)  #250 (line in Coconut source)
    in_comment_multi: Parsec = label(choice([  #251 (line in Coconut source)
        _then(try_(string(lang.commentEnd)), _unit),  #252 (line in Coconut source)
        _then(multi_line_comment, lazy(lambda: in_comment_multi)),  #253 (line in Coconut source)
        _then(skipMany1(noneOf(start_end)), lazy(lambda: in_comment_multi)),  #254 (line in Coconut source)
        _then(oneOf(start_end), lazy(lambda: in_comment_multi))]),  #255 (line in Coconut source)
        "end of comment")  #256 (line in Coconut source)
    in_comment_single: Parsec = label(choice([  #257 (line in Coconut source)
        _then(try_(string(lang.commentEnd)), _unit),  #258 (line in Coconut source)
        _then(skipMany1(noneOf(start_end)), lazy(lambda: in_comment_single)),  #259 (line in Coconut source)
        _then(oneOf(start_end), lazy(lambda: in_comment_single))]),  #260 (line in Coconut source)
        "end of comment")  #261 (line in Coconut source)
    no_line = not lang.commentLine  #262 (line in Coconut source)
    no_multi = not lang.commentStart  #263 (line in Coconut source)
    white_space = (  #264 (line in Coconut source)
        skipMany(label(simple_space, "")) if no_line and no_multi  #265 (line in Coconut source)
        else skipMany(label((_alt)(simple_space, multi_line_comment), "")) if no_line  #266 (line in Coconut source)
        else skipMany(label((_alt)(simple_space, one_line_comment), "")) if no_multi  #267 (line in Coconut source)
        else skipMany(label(choice([simple_space, one_line_comment, multi_line_comment]), "")))  #268 (line in Coconut source)

    @_coconut_tco  #271 (line in Coconut source)
    def lexeme(p: T.Any) -> Parsec:  #271 (line in Coconut source)
        return _coconut_tail_call_of(_keep)(p, white_space)  #271 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexeme, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #271 (line in Coconut source)


    @_coconut_tco  #273 (line in Coconut source)
    def symbol(name: str) -> Parsec:  #273 (line in Coconut source)
        return _coconut_tail_call_of(lexeme)(string(name))  #273 (line in Coconut source)

# identifiers and reserved words
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol, None, lambda: {"str": lambda: str, "Parsec": lambda: Parsec})  #273 (line in Coconut source)


    reserved_names = (  #276 (line in Coconut source)
        frozenset(lang.reservedNames) if lang.caseSensitive else frozenset((n.lower() for n in lang.reservedNames)))  #277 (line in Coconut source)

    def is_reserved_name(name: str) -> bool:  #280 (line in Coconut source)
        return (name if lang.caseSensitive else name.lower()) in reserved_names  #280 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_reserved_name, None, lambda: {"str": lambda: str, "bool": lambda: bool})  #280 (line in Coconut source)


    ident_parser = label(_cons_str(lang.identStart, many(ident_letter)), "identifier")  #282 (line in Coconut source)
    identifier = lexeme(  #283 (line in Coconut source)
        try_(  #284 (line in Coconut source)
            _bind(  #285 (line in Coconut source)
                ident_parser,  #286 (line in Coconut source)
                lambda name: unexpected("reserved word " + show(name)) if is_reserved_name(name) else _pure(name))))  #287 (line in Coconut source)

    @_coconut_tco  #292 (line in Coconut source)
    def case_string(name: str) -> Parsec:  #292 (line in Coconut source)
        if lang.caseSensitive:  #292 (line in Coconut source)
            return _coconut_tail_call_of(string)(name)  #292 (line in Coconut source)
        return _coconut_tail_call_of(_caseless)(name)  #292 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(case_string, None, lambda: {"str": lambda: str, "Parsec": lambda: Parsec})  #292 (line in Coconut source)


    @_coconut_tco  #294 (line in Coconut source)
    def reserved(name: str) -> Parsec:  #294 (line in Coconut source)
        return _coconut_tail_call_of(lexeme)(try_(_then(case_string(name), label(notFollowedBy(ident_letter), "end of " + show(name)))))  #295 (line in Coconut source)

# operators
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reserved, None, lambda: {"str": lambda: str, "Parsec": lambda: Parsec})  #294 (line in Coconut source)


    oper = label(_cons_str(lang.opStart, many(op_letter)), "operator")  #298 (line in Coconut source)
    operator = lexeme(  #299 (line in Coconut source)
        try_(  #300 (line in Coconut source)
            _bind(  #301 (line in Coconut source)
                oper,  #302 (line in Coconut source)
                lambda name: unexpected("reserved operator " + show(name)) if name in lang.reservedOpNames else _pure(name))))  #303 (line in Coconut source)

    @_coconut_tco  #308 (line in Coconut source)
    def reservedOp(name: str) -> Parsec:  #308 (line in Coconut source)
        return _coconut_tail_call_of(lexeme)(try_(_then(string(name), label(notFollowedBy(op_letter), "end of " + show(name)))))  #309 (line in Coconut source)

# literals
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reservedOp, None, lambda: {"str": lambda: str, "Parsec": lambda: Parsec})  #308 (line in Coconut source)


    char_literal = label(  #312 (line in Coconut source)
        lexeme(between(char("'"), label(char("'"), "end of character"), _character_char)), "character")  #313 (line in Coconut source)
    string_literal = label(  #315 (line in Coconut source)
        lexeme(_map(_string_from_chars, between(char('"'), label(char('"'), "end of string"), many(_string_char)))),  #316 (line in Coconut source)
        "literal string")  #317 (line in Coconut source)
    natural = label(lexeme(_nat), "natural")  #319 (line in Coconut source)
    integer = label(lexeme(_bind(lexeme(_sign), lambda f: _map(f, _nat))), "integer")  #320 (line in Coconut source)
    float_ = label(lexeme(_floating), "float")  #321 (line in Coconut source)
    natural_or_float = label(lexeme(_nat_float), "number")  #322 (line in Coconut source)

# punctuation
    @_coconut_tco  #325 (line in Coconut source)
    def parens(p: T.Any) -> Parsec:  #325 (line in Coconut source)
        return _coconut_tail_call_of(between)(symbol("("), symbol(")"), p)  #325 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #325 (line in Coconut source)


    @_coconut_tco  #327 (line in Coconut source)
    def braces(p: T.Any) -> Parsec:  #327 (line in Coconut source)
        return _coconut_tail_call_of(between)(symbol("{"), symbol("}"), p)  #327 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(braces, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #327 (line in Coconut source)


    @_coconut_tco  #329 (line in Coconut source)
    def angles(p: T.Any) -> Parsec:  #329 (line in Coconut source)
        return _coconut_tail_call_of(between)(symbol("<"), symbol(">"), p)  #329 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(angles, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #329 (line in Coconut source)


    @_coconut_tco  #331 (line in Coconut source)
    def brackets(p: T.Any) -> Parsec:  #331 (line in Coconut source)
        return _coconut_tail_call_of(between)(symbol("["), symbol("]"), p)  #331 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(brackets, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #331 (line in Coconut source)


    semi = symbol(";")  #333 (line in Coconut source)
    comma = symbol(",")  #334 (line in Coconut source)

    return GenTokenParser(  #336 (line in Coconut source)
        identifier=identifier,  #337 (line in Coconut source)
        reserved=reserved,  #338 (line in Coconut source)
        operator=operator,  #339 (line in Coconut source)
        reservedOp=reservedOp,  #340 (line in Coconut source)
        charLiteral=char_literal,  #341 (line in Coconut source)
        stringLiteral=string_literal,  #342 (line in Coconut source)
        natural=natural,  #343 (line in Coconut source)
        integer=integer,  #344 (line in Coconut source)
        float=float_,  #345 (line in Coconut source)
        naturalOrFloat=natural_or_float,  #346 (line in Coconut source)
        decimal=_decimal,  #347 (line in Coconut source)
        hexadecimal=_hexadecimal,  #348 (line in Coconut source)
        octal=_octal,  #349 (line in Coconut source)
        symbol=symbol,  #350 (line in Coconut source)
        lexeme=lexeme,  #351 (line in Coconut source)
        whiteSpace=white_space,  #352 (line in Coconut source)
        parens=parens,  #353 (line in Coconut source)
        braces=braces,  #354 (line in Coconut source)
        angles=angles,  #355 (line in Coconut source)
        brackets=brackets,  #356 (line in Coconut source)
        squares=brackets,  #357 (line in Coconut source)
        semi=semi,  #358 (line in Coconut source)
        comma=comma,  #359 (line in Coconut source)
        colon=symbol(":"),  #360 (line in Coconut source)
        dot=symbol("."),  #361 (line in Coconut source)
        semiSep=lambda p: sepBy(p, semi),  #362 (line in Coconut source)
        semiSep1=lambda p: sepBy1(p, semi),  #363 (line in Coconut source)
        commaSep=lambda p: sepBy(p, comma),  #364 (line in Coconut source)
        commaSep1=lambda p: sepBy1(p, comma))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeTokenParser)  #238 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def _caseless(name: str) -> Parsec:  #369 (line in Coconut source)
    """name, matched without regard to case (returning name itself)."""  #370 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(_then, {1: _pure(name)}, 2, ())))(reduce(  #371 (line in Coconut source)
        lambda acc, c: _then(acc, label(satisfy(((lambda _: _.lower() == c.lower()) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _.lower() == c.lower()))), show(c))),  #372 (line in Coconut source)
        name,  #373 (line in Coconut source)
        _unit))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caseless)  #369 (line in Coconut source)


__all__ = [  #378 (line in Coconut source)
    "LanguageDef",  #379 (line in Coconut source)
    "GenLanguageDef",  #380 (line in Coconut source)
    "GenTokenParser",  #381 (line in Coconut source)
    "TokenParser",  #382 (line in Coconut source)
    "makeTokenParser"]  #383 (line in Coconut source)
