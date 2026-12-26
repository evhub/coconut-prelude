#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf4382e03

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)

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


class LanguageDef(_coconut.NamedTuple("LanguageDef", [("commentStart", 'str'), ("commentEnd", 'str'), ("commentLine", 'str'), ("nestedComments", 'bool'), ("identStart", 'T.Any'), ("identLetter", 'T.Any'), ("opStart", 'T.Any'), ("opLetter", 'T.Any'), ("reservedNames", '_coconut.typing.Sequence[str]'), ("reservedOpNames", '_coconut.typing.Sequence[str]'), ("caseSensitive", 'bool')])):  #55 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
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


class GenTokenParser(_coconut.NamedTuple("GenTokenParser", [("identifier", 'Parsec'), ("reserved", '_coconut.typing.Callable[[str], Parsec]'), ("operator", 'Parsec'), ("reservedOp", '_coconut.typing.Callable[[str], Parsec]'), ("charLiteral", 'Parsec'), ("stringLiteral", 'Parsec'), ("natural", 'Parsec'), ("integer", 'Parsec'), ("float", 'Parsec'), ("naturalOrFloat", 'Parsec'), ("decimal", 'Parsec'), ("hexadecimal", 'Parsec'), ("octal", 'Parsec'), ("symbol", '_coconut.typing.Callable[[str], Parsec]'), ("lexeme", '_coconut.typing.Callable[[T.Any], Parsec]'), ("whiteSpace", 'Parsec'), ("parens", '_coconut.typing.Callable[[T.Any], Parsec]'), ("braces", '_coconut.typing.Callable[[T.Any], Parsec]'), ("angles", '_coconut.typing.Callable[[T.Any], Parsec]'), ("brackets", '_coconut.typing.Callable[[T.Any], Parsec]'), ("squares", '_coconut.typing.Callable[[T.Any], Parsec]'), ("semi", 'Parsec'), ("comma", 'Parsec'), ("colon", 'Parsec'), ("dot", 'Parsec'), ("semiSep", '_coconut.typing.Callable[[T.Any], Parsec]'), ("semiSep1", '_coconut.typing.Callable[[T.Any], Parsec]'), ("commaSep", '_coconut.typing.Callable[[T.Any], Parsec]'), ("commaSep1", '_coconut.typing.Callable[[T.Any], Parsec]')])):  #82 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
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
_zero_number: Parsec = label(  #168 (line in Coconut source)
    _then(char("0"), choice([_hexadecimal, _octal, _decimal, _pure(0)])), "")  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)
_nat: Parsec = (_alt)(_zero_number, _decimal)  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)

_sign: Parsec = choice([  #173 (line in Coconut source)
    _then(char("-"), _pure(lambda n: -n)),  #174 (line in Coconut source)
    _then(char("+"), _pure(ident)),  #175 (line in Coconut source)
    _pure(ident)])  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)

_fraction: Parsec = label(  #179 (line in Coconut source)
    _then(char("."), _map(lambda ds: "." + "".join(ds), label(many1(digit), "fraction"))),  #180 (line in Coconut source)
    "fraction")  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)

_exponent: Parsec = label(  #184 (line in Coconut source)
    _then(  #185 (line in Coconut source)
        oneOf("eE"),  #186 (line in Coconut source)
        _bind(_sign, lambda f: _map(lambda e: "e" + str(f(e)), label(_decimal, "exponent")))),  #187 (line in Coconut source)
    "exponent")  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _fract_exponent(n: int) -> Parsec:  #193 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(  #194 (line in Coconut source)
        _bind(  #195 (line in Coconut source)
            _fraction,  #196 (line in Coconut source)
            lambda fract: _map(lambda expo: float(str(n) + fract + expo), option("", _exponent))),  #197 (line in Coconut source)
        _map(lambda expo: float(str(n) + expo), _exponent))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fract_exponent)  #193 (line in Coconut source)


_floating: Parsec = _bind(_decimal, _fract_exponent)  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)
_decimal_float: Parsec = _bind(  #204 (line in Coconut source)
    _decimal, lambda n: option(Left(n), _map(Right, _fract_exponent(n))))  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)
_zero_num_float: Parsec = choice([  #207 (line in Coconut source)
    _map(Left, (_alt)(_hexadecimal, _octal)),  #208 (line in Coconut source)
    _decimal_float,  #209 (line in Coconut source)
    _map(Right, _fract_exponent(0)),  #210 (line in Coconut source)
    _pure(Left(0))])  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)
_nat_float: Parsec = (_alt)(_then(char("0"), _zero_num_float), _decimal_float)  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)


# Character and string literals:

_escapes: T.Dict[str, str] = {  #218 (line in Coconut source)
    "a": "\a",  #219 (line in Coconut source)
    "b": "\b",  #220 (line in Coconut source)
    "f": "\f",  #221 (line in Coconut source)
    "n": "\n",  #222 (line in Coconut source)
    "r": "\r",  #223 (line in Coconut source)
    "t": "\t",  #224 (line in Coconut source)
    "v": "\v",  #225 (line in Coconut source)
    "\\": "\\",  #226 (line in Coconut source)
    '"': '"',  #227 (line in Coconut source)
    "'": "'"}  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #218 (line in Coconut source)

_char_esc: Parsec = _map(_escapes.__getitem__, oneOf("".join(_escapes)))  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #231 (line in Coconut source)
_char_num: Parsec = _map(  #232 (line in Coconut source)
    chr,  #233 (line in Coconut source)
    choice([  #234 (line in Coconut source)
            _decimal,  #236 (line in Coconut source)
            _then(char("x"), _number(16, hexDigit)),  #237 (line in Coconut source)
            _then(char("o"), _number(8, octDigit))]))  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)
_char_control: Parsec = _then(  #242 (line in Coconut source)
    char("^"), _map(lambda c: chr(ord(c) - ord("A") + 1), satisfy(lambda c: "A" <= c <= "_")))  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)
_escape_code: Parsec = label(  #245 (line in Coconut source)
    choice([_char_esc, _char_num, _char_control]), "escape code")  #246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)

_char_letter: Parsec = satisfy(lambda c: c != "'" and c != "\\" and c > "\x1a")  #249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #249 (line in Coconut source)
_char_escape: Parsec = _then(char("\\"), _escape_code)  #250 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #250 (line in Coconut source)
_character_char: Parsec = label((_alt)(_char_letter, _char_escape), "literal character")  #251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #251 (line in Coconut source)

_string_letter: Parsec = satisfy(lambda c: c != '"' and c != "\\" and c > "\x1a")  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)
#: a gap (backslash, white space, backslash) or \& stands for no character
_escape_gap: Parsec = _then(  #255 (line in Coconut source)
    many1(satisfy(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace")))), label(char("\\"), "end of string gap"))  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #255 (line in Coconut source)
_escape_empty: Parsec = char("&")  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #258 (line in Coconut source)
_string_escape: Parsec = _then(  #259 (line in Coconut source)
    char("\\"),  #260 (line in Coconut source)
    choice([  #261 (line in Coconut source)
            _then(_escape_gap, _pure(nothing)),  #263 (line in Coconut source)
            _then(_escape_empty, _pure(nothing)),  #264 (line in Coconut source)
            _map(Just, _escape_code)]))  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #259 (line in Coconut source)
_string_char: Parsec = label(  #269 (line in Coconut source)
    (_alt)(_map(Just, _string_letter), _string_escape), "string character")  #270 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)


def _string_from_chars(chars: T.List[T.Any]) -> str:  #274 (line in Coconut source)
    return "".join((c.x for c in chars if (isinstance)(c, Just)))  #275 (line in Coconut source)


# The token parser:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string_from_chars)  #274 (line in Coconut source)


def makeTokenParser(lang: LanguageDef) -> GenTokenParser:  #281 (line in Coconut source)
    """
    makeTokenParser :: GenLanguageDef s u m -> GenTokenParser s u m
    """  #284 (line in Coconut source)
    ident_letter = asParsec(lang.identLetter)  #285 (line in Coconut source)
    op_letter = asParsec(lang.opLetter)  #286 (line in Coconut source)

    # white space and comments
    simple_space = skipMany1(satisfy(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace"))))  #289 (line in Coconut source)
    one_line_comment = _then(  #290 (line in Coconut source)
        try_(string(lang.commentLine)), skipMany(satisfy(((lambda _: _ != "\n") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != "\n")))))  #291 (line in Coconut source)
    start_end = "".join(dict.fromkeys(lang.commentEnd + lang.commentStart))  #293 (line in Coconut source)
    in_comment: Parsec = lazy(  #294 (line in Coconut source)
        lambda: in_comment_multi if lang.nestedComments else in_comment_single)  #295 (line in Coconut source)
    multi_line_comment = _then(try_(string(lang.commentStart)), in_comment)  #297 (line in Coconut source)
    in_comment_multi: Parsec = label(choice([  #298 (line in Coconut source)
        _then(try_(string(lang.commentEnd)), _unit),  #299 (line in Coconut source)
        _then(multi_line_comment, lazy(lambda: in_comment_multi)),  #300 (line in Coconut source)
        _then(skipMany1(noneOf(start_end)), lazy(lambda: in_comment_multi)),  #301 (line in Coconut source)
        _then(oneOf(start_end), lazy(lambda: in_comment_multi))]),  #302 (line in Coconut source)
        "end of comment")  #303 (line in Coconut source)
    in_comment_single: Parsec = label(choice([  #304 (line in Coconut source)
        _then(try_(string(lang.commentEnd)), _unit),  #305 (line in Coconut source)
        _then(skipMany1(noneOf(start_end)), lazy(lambda: in_comment_single)),  #306 (line in Coconut source)
        _then(oneOf(start_end), lazy(lambda: in_comment_single))]),  #307 (line in Coconut source)
        "end of comment")  #308 (line in Coconut source)
    no_line = not lang.commentLine  #309 (line in Coconut source)
    no_multi = not lang.commentStart  #310 (line in Coconut source)
    white_space = (  #311 (line in Coconut source)
        skipMany(label(simple_space, "")) if no_line and no_multi  #312 (line in Coconut source)
        else skipMany(label((_alt)(simple_space, multi_line_comment), "")) if no_line  #313 (line in Coconut source)
        else skipMany(label((_alt)(simple_space, one_line_comment), "")) if no_multi  #314 (line in Coconut source)
        else skipMany(  #315 (line in Coconut source)
            label(choice([simple_space, one_line_comment, multi_line_comment]), "")))  #316 (line in Coconut source)

    @_coconut_tco  #320 (line in Coconut source)
    def lexeme(p: T.Any) -> Parsec:  #320 (line in Coconut source)
        return _coconut_tail_call_of(_keep)(p, white_space)  #320 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexeme, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #320 (line in Coconut source)


    @_coconut_tco  #322 (line in Coconut source)
    def symbol(name: str) -> Parsec:  #322 (line in Coconut source)
        return _coconut_tail_call_of(lexeme)(string(name))  #322 (line in Coconut source)

    # identifiers and reserved words
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol, None, lambda: {"str": lambda: str, "Parsec": lambda: Parsec})  #322 (line in Coconut source)


    reserved_names = (  #325 (line in Coconut source)
        frozenset(lang.reservedNames)  #326 (line in Coconut source)
        if lang.caseSensitive  #327 (line in Coconut source)
        else frozenset((n.lower() for n in lang.reservedNames)))  #328 (line in Coconut source)

    def is_reserved_name(name: str) -> bool:  #331 (line in Coconut source)
        return ((name if lang.caseSensitive else name.lower()) in reserved_names)  #332 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_reserved_name, None, lambda: {"str": lambda: str, "bool": lambda: bool})  #331 (line in Coconut source)


    ident_parser = label(_cons_str(lang.identStart, many(ident_letter)), "identifier")  #335 (line in Coconut source)
    identifier = lexeme(  #336 (line in Coconut source)
        try_(  #337 (line in Coconut source)
            _bind(  #338 (line in Coconut source)
                ident_parser,  #339 (line in Coconut source)
                lambda name: unexpected("reserved word " + show(name)) if is_reserved_name(  #340 (line in Coconut source)
                    name  #341 (line in Coconut source)
                ) else _pure(name))))  #342 (line in Coconut source)

    @_coconut_tco  #347 (line in Coconut source)
    def case_string(name: str) -> Parsec:  #347 (line in Coconut source)
        if lang.caseSensitive:  #348 (line in Coconut source)
            return _coconut_tail_call_of(string)(name)  #348 (line in Coconut source)
        return _coconut_tail_call_of(_caseless)(name)  #348 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(case_string, None, lambda: {"str": lambda: str, "Parsec": lambda: Parsec})  #347 (line in Coconut source)


    @_coconut_tco  #351 (line in Coconut source)
    def reserved(name: str) -> Parsec:  #351 (line in Coconut source)
        return _coconut_tail_call_of(lexeme)(  #352 (line in Coconut source)
            try_(  #353 (line in Coconut source)
                _then(  #354 (line in Coconut source)
                    case_string(name),  #355 (line in Coconut source)
                    label(notFollowedBy(ident_letter), "end of " + show(name)))))  #356 (line in Coconut source)

    # operators
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reserved, None, lambda: {"str": lambda: str, "Parsec": lambda: Parsec})  #351 (line in Coconut source)


    oper = label(_cons_str(lang.opStart, many(op_letter)), "operator")  #362 (line in Coconut source)
    operator = lexeme(  #363 (line in Coconut source)
        try_(  #364 (line in Coconut source)
            _bind(  #365 (line in Coconut source)
                oper,  #366 (line in Coconut source)
                lambda name: unexpected(  #367 (line in Coconut source)
                    "reserved operator " + show(name)  #368 (line in Coconut source)
                ) if name in lang.reservedOpNames else _pure(name))))  #369 (line in Coconut source)

    @_coconut_tco  #374 (line in Coconut source)
    def reservedOp(name: str) -> Parsec:  #374 (line in Coconut source)
        return _coconut_tail_call_of(lexeme)(  #375 (line in Coconut source)
            try_(  #376 (line in Coconut source)
                _then(  #377 (line in Coconut source)
                    string(name), label(notFollowedBy(op_letter), "end of " + show(name)))))  #378 (line in Coconut source)

    # literals
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reservedOp, None, lambda: {"str": lambda: str, "Parsec": lambda: Parsec})  #374 (line in Coconut source)


    char_literal = label(  #384 (line in Coconut source)
        lexeme(  #385 (line in Coconut source)
            between(char("'"), label(char("'"), "end of character"), _character_char)),  #386 (line in Coconut source)
        "character")  #388 (line in Coconut source)
    string_literal = label(  #390 (line in Coconut source)
        lexeme(  #391 (line in Coconut source)
            _map(  #392 (line in Coconut source)
                _string_from_chars,  #393 (line in Coconut source)
                between(  #394 (line in Coconut source)
                    char('"'), label(char('"'), "end of string"), many(_string_char)))),  #395 (line in Coconut source)
        "literal string")  #399 (line in Coconut source)
    natural = label(lexeme(_nat), "natural")  #401 (line in Coconut source)
    integer = label(lexeme(_bind(lexeme(_sign), lambda f: _map(f, _nat))), "integer")  #402 (line in Coconut source)
    float_ = label(lexeme(_floating), "float")  #403 (line in Coconut source)
    natural_or_float = label(lexeme(_nat_float), "number")  #404 (line in Coconut source)

    # punctuation
    @_coconut_tco  #407 (line in Coconut source)
    def parens(p: T.Any) -> Parsec:  #407 (line in Coconut source)
        return _coconut_tail_call_of(between)(symbol("("), symbol(")"), p)  #407 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #407 (line in Coconut source)


    @_coconut_tco  #409 (line in Coconut source)
    def braces(p: T.Any) -> Parsec:  #409 (line in Coconut source)
        return _coconut_tail_call_of(between)(symbol("{"), symbol("}"), p)  #409 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(braces, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #409 (line in Coconut source)


    @_coconut_tco  #411 (line in Coconut source)
    def angles(p: T.Any) -> Parsec:  #411 (line in Coconut source)
        return _coconut_tail_call_of(between)(symbol("<"), symbol(">"), p)  #411 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(angles, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #411 (line in Coconut source)


    @_coconut_tco  #413 (line in Coconut source)
    def brackets(p: T.Any) -> Parsec:  #413 (line in Coconut source)
        return _coconut_tail_call_of(between)(symbol("["), symbol("]"), p)  #413 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(brackets, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #413 (line in Coconut source)


    semi = symbol(";")  #415 (line in Coconut source)
    comma = symbol(",")  #416 (line in Coconut source)

    return GenTokenParser(  #418 (line in Coconut source)
        identifier=identifier,  #419 (line in Coconut source)
        reserved=reserved,  #420 (line in Coconut source)
        operator=operator,  #421 (line in Coconut source)
        reservedOp=reservedOp,  #422 (line in Coconut source)
        charLiteral=char_literal,  #423 (line in Coconut source)
        stringLiteral=string_literal,  #424 (line in Coconut source)
        natural=natural,  #425 (line in Coconut source)
        integer=integer,  #426 (line in Coconut source)
        float=float_,  #427 (line in Coconut source)
        naturalOrFloat=natural_or_float,  #428 (line in Coconut source)
        decimal=_decimal,  #429 (line in Coconut source)
        hexadecimal=_hexadecimal,  #430 (line in Coconut source)
        octal=_octal,  #431 (line in Coconut source)
        symbol=symbol,  #432 (line in Coconut source)
        lexeme=lexeme,  #433 (line in Coconut source)
        whiteSpace=white_space,  #434 (line in Coconut source)
        parens=parens,  #435 (line in Coconut source)
        braces=braces,  #436 (line in Coconut source)
        angles=angles,  #437 (line in Coconut source)
        brackets=brackets,  #438 (line in Coconut source)
        squares=brackets,  #439 (line in Coconut source)
        semi=semi,  #440 (line in Coconut source)
        comma=comma,  #441 (line in Coconut source)
        colon=symbol(":"),  #442 (line in Coconut source)
        dot=symbol("."),  #443 (line in Coconut source)
        semiSep=lambda p: sepBy(p, semi),  #444 (line in Coconut source)
        semiSep1=lambda p: sepBy1(p, semi),  #445 (line in Coconut source)
        commaSep=lambda p: sepBy(p, comma),  #446 (line in Coconut source)
        commaSep1=lambda p: sepBy1(p, comma))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeTokenParser)  #281 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def _caseless(name: str) -> Parsec:  #451 (line in Coconut source)
    """name, matched without regard to case (returning name itself)."""  #452 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(_then, {1: _pure(name)}, 2, ())))(reduce(  #453 (line in Coconut source)
        lambda acc, c: _then(acc, label(satisfy(((lambda _: _.lower() == c.lower()) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _.lower() == c.lower()))), show(c))),  #454 (line in Coconut source)
        name,  #455 (line in Coconut source)
        _unit))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caseless)  #451 (line in Coconut source)


__all__ = [  #460 (line in Coconut source)
    "LanguageDef",  #461 (line in Coconut source)
    "GenLanguageDef",  #462 (line in Coconut source)
    "GenTokenParser",  #463 (line in Coconut source)
    "TokenParser",  #464 (line in Coconut source)
    "makeTokenParser"]  #465 (line in Coconut source)
