#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa6d34dfc

# Compiled with Coconut version 3.4.0-post_dev142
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
    from prelude import operator *>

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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)

from prelude.base.classes import pure  #25 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.base.types import Left  #26 (line in Coconut source)
from prelude.base.types import Right  #26 (line in Coconut source)
from prelude.base.show import show  #27 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #28 (line in Coconut source)
from prelude.Text.Parsec import asParsec  #28 (line in Coconut source)
from prelude.Text.Parsec import lazy  #28 (line in Coconut source)
from prelude.Text.Parsec import satisfy  #28 (line in Coconut source)
from prelude.Text.Parsec import char  #28 (line in Coconut source)
from prelude.Text.Parsec import string  #28 (line in Coconut source)
from prelude.Text.Parsec import oneOf  #28 (line in Coconut source)
from prelude.Text.Parsec import noneOf  #28 (line in Coconut source)
from prelude.Text.Parsec import digit  #28 (line in Coconut source)
from prelude.Text.Parsec import hexDigit  #28 (line in Coconut source)
from prelude.Text.Parsec import octDigit  #28 (line in Coconut source)
from prelude.Text.Parsec import many  #28 (line in Coconut source)
from prelude.Text.Parsec import many1  #28 (line in Coconut source)
from prelude.Text.Parsec import skipMany  #28 (line in Coconut source)
from prelude.Text.Parsec import skipMany1  #28 (line in Coconut source)
from prelude.Text.Parsec import try_  #28 (line in Coconut source)
from prelude.Text.Parsec import label  #28 (line in Coconut source)
from prelude.Text.Parsec import unexpected  #28 (line in Coconut source)
from prelude.Text.Parsec import notFollowedBy  #28 (line in Coconut source)
from prelude.Text.Parsec import between  #28 (line in Coconut source)
from prelude.Text.Parsec import sepBy  #28 (line in Coconut source)
from prelude.Text.Parsec import sepBy1  #28 (line in Coconut source)
from prelude.Text.Parsec import option  #28 (line in Coconut source)
from prelude.Text.Parsec import choice  #28 (line in Coconut source)


class LanguageDef(_coconut.NamedTuple("LanguageDef", [("commentStart", 'str'), ("commentEnd", 'str'), ("commentLine", 'str'), ("nestedComments", 'bool'), ("identStart", 'T.Any'), ("identLetter", 'T.Any'), ("opStart", 'T.Any'), ("opLetter", 'T.Any'), ("reservedNames", '_coconut.typing.Sequence[str]'), ("reservedOpNames", '_coconut.typing.Sequence[str]'), ("caseSensitive", 'bool')])):  #56 (line in Coconut source)
    """
    data GenLanguageDef s u m = LanguageDef {
        commentStart, commentEnd, commentLine :: String,
        nestedComments :: Bool,
        identStart, identLetter, opStart, opLetter :: ParsecT s u m Char,
        reservedNames, reservedOpNames :: [String],
        caseSensitive :: Bool}
    -- (an empty comment string means the language has no such comments)
    """  #77 (line in Coconut source)


    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('commentStart', 'commentEnd', 'commentLine', 'nestedComments', 'identStart', 'identLetter', 'opStart', 'opLetter', 'reservedNames', 'reservedOpNames', 'caseSensitive')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        commentStart: str  #56 (line in Coconut source)
        commentEnd: str  #56 (line in Coconut source)
        commentLine: str  #56 (line in Coconut source)
        nestedComments: bool  #56 (line in Coconut source)
        identStart: T.Any  #56 (line in Coconut source)
        identLetter: T.Any  #56 (line in Coconut source)
        opStart: T.Any  #56 (line in Coconut source)
        opLetter: T.Any  #56 (line in Coconut source)
        reservedNames: _coconut.typing.Sequence[str]  #56 (line in Coconut source)
        reservedOpNames: _coconut.typing.Sequence[str]  #56 (line in Coconut source)
        caseSensitive: bool  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (commentStart, commentEnd, commentLine, nestedComments, identStart, identLetter, opStart, opLetter, reservedNames, reservedOpNames, caseSensitive,) = _coconut.data_field_getters(11)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    def __new__(cls,  #56 (line in Coconut source)
        commentStart: str="",  #57 (line in Coconut source)
        commentEnd: str="",  #58 (line in Coconut source)
        commentLine: str="",  #59 (line in Coconut source)
        nestedComments: bool=True,  #60 (line in Coconut source)
        identStart: T.Any=None,  #61 (line in Coconut source)
        identLetter: T.Any=None,  #62 (line in Coconut source)
        opStart: T.Any=None,  #63 (line in Coconut source)
        opLetter: T.Any=None,  #64 (line in Coconut source)
        reservedNames: _coconut.typing.Sequence[str]=(),  #65 (line in Coconut source)
        reservedOpNames: _coconut.typing.Sequence[str]=(),  #66 (line in Coconut source)
        caseSensitive: bool=True):  #67 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (commentStart, commentEnd, commentLine, nestedComments, identStart, identLetter, opStart, opLetter, reservedNames, reservedOpNames, caseSensitive))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #56 (line in Coconut source)
        _field_defaults = {"commentStart": __new__.__defaults__[0], "commentEnd": __new__.__defaults__[1], "commentLine": __new__.__defaults__[2], "nestedComments": __new__.__defaults__[3], "identStart": __new__.__defaults__[4], "identLetter": __new__.__defaults__[5], "opStart": __new__.__defaults__[6], "opLetter": __new__.__defaults__[7], "reservedNames": __new__.__defaults__[8], "reservedOpNames": __new__.__defaults__[9], "caseSensitive": __new__.__defaults__[10]}  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('commentStart', 'commentEnd', 'commentLine', 'nestedComments', 'identStart', 'identLetter', 'opStart', 'opLetter', 'reservedNames', 'reservedOpNames', 'caseSensitive'))  #56 (line in Coconut source)

GenLanguageDef = LanguageDef  #80 (line in Coconut source)


class GenTokenParser(_coconut.NamedTuple("GenTokenParser", [("identifier", 'Parsec'), ("reserved", '_coconut.typing.Callable[[str], Parsec]'), ("operator", 'Parsec'), ("reservedOp", '_coconut.typing.Callable[[str], Parsec]'), ("charLiteral", 'Parsec'), ("stringLiteral", 'Parsec'), ("natural", 'Parsec'), ("integer", 'Parsec'), ("float", 'Parsec'), ("naturalOrFloat", 'Parsec'), ("decimal", 'Parsec'), ("hexadecimal", 'Parsec'), ("octal", 'Parsec'), ("symbol", '_coconut.typing.Callable[[str], Parsec]'), ("lexeme", '_coconut.typing.Callable[[T.Any], Parsec]'), ("whiteSpace", 'Parsec'), ("parens", '_coconut.typing.Callable[[T.Any], Parsec]'), ("braces", '_coconut.typing.Callable[[T.Any], Parsec]'), ("angles", '_coconut.typing.Callable[[T.Any], Parsec]'), ("brackets", '_coconut.typing.Callable[[T.Any], Parsec]'), ("squares", '_coconut.typing.Callable[[T.Any], Parsec]'), ("semi", 'Parsec'), ("comma", 'Parsec'), ("colon", 'Parsec'), ("dot", 'Parsec'), ("semiSep", '_coconut.typing.Callable[[T.Any], Parsec]'), ("semiSep1", '_coconut.typing.Callable[[T.Any], Parsec]'), ("commaSep", '_coconut.typing.Callable[[T.Any], Parsec]'), ("commaSep1", '_coconut.typing.Callable[[T.Any], Parsec]')])):  #83 (line in Coconut source)
    """
    data GenTokenParser s u m = TokenParser {identifier :: ParsecT s u m String, ...}
    -- the lexers makeTokenParser builds (the ones taking a parser or a
    --  string are functions)
    """  #118 (line in Coconut source)


    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('identifier', 'reserved', 'operator', 'reservedOp', 'charLiteral', 'stringLiteral', 'natural', 'integer', 'float', 'naturalOrFloat', 'decimal', 'hexadecimal', 'octal', 'symbol', 'lexeme', 'whiteSpace', 'parens', 'braces', 'angles', 'brackets', 'squares', 'semi', 'comma', 'colon', 'dot', 'semiSep', 'semiSep1', 'commaSep', 'commaSep1')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        identifier: Parsec  #83 (line in Coconut source)
        reserved: _coconut.typing.Callable[[str], Parsec]  #83 (line in Coconut source)
        operator: Parsec  #83 (line in Coconut source)
        reservedOp: _coconut.typing.Callable[[str], Parsec]  #83 (line in Coconut source)
        charLiteral: Parsec  #83 (line in Coconut source)
        stringLiteral: Parsec  #83 (line in Coconut source)
        natural: Parsec  #83 (line in Coconut source)
        integer: Parsec  #83 (line in Coconut source)
        float: Parsec  #83 (line in Coconut source)
        naturalOrFloat: Parsec  #83 (line in Coconut source)
        decimal: Parsec  #83 (line in Coconut source)
        hexadecimal: Parsec  #83 (line in Coconut source)
        octal: Parsec  #83 (line in Coconut source)
        symbol: _coconut.typing.Callable[[str], Parsec]  #83 (line in Coconut source)
        lexeme: _coconut.typing.Callable[[T.Any], Parsec]  #83 (line in Coconut source)
        whiteSpace: Parsec  #83 (line in Coconut source)
        parens: _coconut.typing.Callable[[T.Any], Parsec]  #83 (line in Coconut source)
        braces: _coconut.typing.Callable[[T.Any], Parsec]  #83 (line in Coconut source)
        angles: _coconut.typing.Callable[[T.Any], Parsec]  #83 (line in Coconut source)
        brackets: _coconut.typing.Callable[[T.Any], Parsec]  #83 (line in Coconut source)
        squares: _coconut.typing.Callable[[T.Any], Parsec]  #83 (line in Coconut source)
        semi: Parsec  #83 (line in Coconut source)
        comma: Parsec  #83 (line in Coconut source)
        colon: Parsec  #83 (line in Coconut source)
        dot: Parsec  #83 (line in Coconut source)
        semiSep: _coconut.typing.Callable[[T.Any], Parsec]  #83 (line in Coconut source)
        semiSep1: _coconut.typing.Callable[[T.Any], Parsec]  #83 (line in Coconut source)
        commaSep: _coconut.typing.Callable[[T.Any], Parsec]  #83 (line in Coconut source)
        commaSep1: _coconut.typing.Callable[[T.Any], Parsec]  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (identifier, reserved, operator, reservedOp, charLiteral, stringLiteral, natural, integer, float, naturalOrFloat, decimal, hexadecimal, octal, symbol, lexeme, whiteSpace, parens, braces, angles, brackets, squares, semi, comma, colon, dot, semiSep, semiSep1, commaSep, commaSep1,) = _coconut.data_field_getters(29)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('identifier', 'reserved', 'operator', 'reservedOp', 'charLiteral', 'stringLiteral', 'natural', 'integer', 'float', 'naturalOrFloat', 'decimal', 'hexadecimal', 'octal', 'symbol', 'lexeme', 'whiteSpace', 'parens', 'braces', 'angles', 'brackets', 'squares', 'semi', 'comma', 'colon', 'dot', 'semiSep', 'semiSep1', 'commaSep', 'commaSep1'))  #83 (line in Coconut source)

TokenParser = GenTokenParser  #121 (line in Coconut source)


# Small combinators (on Parsec values, which have no operators of their own):


@_coconut_tco  #127 (line in Coconut source)
def _then(p: T.Any, q: T.Any) -> Parsec:  #127 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(const(q))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #127 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _keep(p: T.Any, q: T.Any) -> Parsec:  #130 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(lambda x: _then(q, _pure(x)))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep)  #130 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _alt(p: T.Any, q: T.Any) -> Parsec:  #133 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #133 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _map(func: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> Parsec:  #136 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__fmap__)(func)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _bind(p: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Parsec:  #139 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(func)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bind)  #139 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _pure(x: T.Any) -> Parsec:  #142 (line in Coconut source)
    return _coconut_tail_call_of(asParsec)(pure(x))  #142 (line in Coconut source)


#: succeeds with () without consuming input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pure)  #142 (line in Coconut source)


_unit: Parsec = _pure(())  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _join(p: T.Any) -> Parsec:  #149 (line in Coconut source)
    return _coconut_tail_call_of(_map)("".join, p)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_join)  #149 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _cons_str(p: T.Any, rest: T.Any) -> Parsec:  #152 (line in Coconut source)
    # c <- p; cs <- rest; return (c : cs), as a str
    return _coconut_tail_call_of(_bind)(p, lambda c: _map(lambda cs: c + "".join(cs), rest))  #154 (line in Coconut source)


# Numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_str)  #152 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _number(base: int, digit_parser: Parsec) -> Parsec:  #160 (line in Coconut source)
    return _coconut_tail_call_of(_map)(lambda ds: int("".join(ds), base), many1(digit_parser))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #160 (line in Coconut source)


_decimal: Parsec = _number(10, digit)  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)
_hexadecimal: Parsec = _then(oneOf("xX"), _number(16, hexDigit))  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)
_octal: Parsec = _then(oneOf("oO"), _number(8, octDigit))  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)

#: 0x1F, 0o17, 017 (a decimal with a leading zero), or 0
_zero_number: Parsec = label(  #169 (line in Coconut source)
    _then(char("0"), choice([_hexadecimal, _octal, _decimal, _pure(0)])), "")  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)
_nat: Parsec = (_alt)(_zero_number, _decimal)  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)

_sign: Parsec = choice([  #174 (line in Coconut source)
    _then(char("-"), _pure(lambda n: -n)),  #175 (line in Coconut source)
    _then(char("+"), _pure(ident)),  #176 (line in Coconut source)
    _pure(ident)])  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)

_fraction: Parsec = label(  #180 (line in Coconut source)
    _then(char("."), _map(lambda ds: "." + "".join(ds), label(many1(digit), "fraction"))),  #181 (line in Coconut source)
    "fraction")  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)

_exponent: Parsec = label(  #185 (line in Coconut source)
    _then(  #186 (line in Coconut source)
        oneOf("eE"),  #187 (line in Coconut source)
        _bind(_sign, lambda f: _map(lambda e: "e" + str(f(e)), label(_decimal, "exponent")))),  #188 (line in Coconut source)
    "exponent")  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #185 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _fract_exponent(n: int) -> Parsec:  #194 (line in Coconut source)
    return _coconut_tail_call_of(_alt)(  #195 (line in Coconut source)
        _bind(  #196 (line in Coconut source)
            _fraction,  #197 (line in Coconut source)
            lambda fract: _map(lambda expo: float(str(n) + fract + expo), option("", _exponent))),  #198 (line in Coconut source)
        _map(lambda expo: float(str(n) + expo), _exponent))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fract_exponent)  #194 (line in Coconut source)


_floating: Parsec = _bind(_decimal, _fract_exponent)  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)
_decimal_float: Parsec = _bind(  #205 (line in Coconut source)
    _decimal, lambda n: option(Left(n), _map(Right, _fract_exponent(n))))  #206 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)
_zero_num_float: Parsec = choice([  #208 (line in Coconut source)
    _map(Left, (_alt)(_hexadecimal, _octal)),  #209 (line in Coconut source)
    _decimal_float,  #210 (line in Coconut source)
    _map(Right, _fract_exponent(0)),  #211 (line in Coconut source)
    _pure(Left(0))])  #212 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #208 (line in Coconut source)
_nat_float: Parsec = (_alt)(_then(char("0"), _zero_num_float), _decimal_float)  #214 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)


# Character and string literals:

_escapes: T.Dict[str, str] = {  #219 (line in Coconut source)
    "a": "\a",  #220 (line in Coconut source)
    "b": "\b",  #221 (line in Coconut source)
    "f": "\f",  #222 (line in Coconut source)
    "n": "\n",  #223 (line in Coconut source)
    "r": "\r",  #224 (line in Coconut source)
    "t": "\t",  #225 (line in Coconut source)
    "v": "\v",  #226 (line in Coconut source)
    "\\": "\\",  #227 (line in Coconut source)
    '"': '"',  #228 (line in Coconut source)
    "'": "'"}  #229 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #219 (line in Coconut source)

_char_esc: Parsec = _map(_escapes.__getitem__, oneOf("".join(_escapes)))  #232 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)
_char_num: Parsec = _map(  #233 (line in Coconut source)
    chr,  #234 (line in Coconut source)
    choice([  #235 (line in Coconut source)
            _decimal,  #237 (line in Coconut source)
            _then(char("x"), _number(16, hexDigit)),  #238 (line in Coconut source)
            _then(char("o"), _number(8, octDigit))]))  #239 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #233 (line in Coconut source)
_char_control: Parsec = _then(  #243 (line in Coconut source)
    char("^"), _map(lambda c: chr(ord(c) - ord("A") + 1), satisfy(lambda c: "A" <= c <= "_")))  #244 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #243 (line in Coconut source)
_escape_code: Parsec = label(  #246 (line in Coconut source)
    choice([_char_esc, _char_num, _char_control]), "escape code")  #247 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #246 (line in Coconut source)

_char_letter: Parsec = satisfy(lambda c: c != "'" and c != "\\" and c > "\x1a")  #250 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #250 (line in Coconut source)
_char_escape: Parsec = _then(char("\\"), _escape_code)  #251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #251 (line in Coconut source)
_character_char: Parsec = label((_alt)(_char_letter, _char_escape), "literal character")  #252 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #252 (line in Coconut source)

_string_letter: Parsec = satisfy(lambda c: c != '"' and c != "\\" and c > "\x1a")  #254 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #254 (line in Coconut source)
#: a gap (backslash, white space, backslash) or \& stands for no character
_escape_gap: Parsec = _then(  #256 (line in Coconut source)
    many1(satisfy(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace")))), label(char("\\"), "end of string gap"))  #257 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)
_escape_empty: Parsec = char("&")  #259 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #259 (line in Coconut source)
_string_escape: Parsec = _then(  #260 (line in Coconut source)
    char("\\"),  #261 (line in Coconut source)
    choice([  #262 (line in Coconut source)
            _then(_escape_gap, _pure(nothing)),  #264 (line in Coconut source)
            _then(_escape_empty, _pure(nothing)),  #265 (line in Coconut source)
            _map(Just, _escape_code)]))  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #260 (line in Coconut source)
_string_char: Parsec = label(  #270 (line in Coconut source)
    (_alt)(_map(Just, _string_letter), _string_escape), "string character")  #271 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #270 (line in Coconut source)


def _string_from_chars(chars: T.List[T.Any]) -> str:  #275 (line in Coconut source)
    return "".join([c.x for c in chars if (isinstance)(c, Just)])  #276 (line in Coconut source)


# The token parser:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string_from_chars)  #275 (line in Coconut source)


def makeTokenParser(lang: LanguageDef) -> GenTokenParser:  #282 (line in Coconut source)
    """
    makeTokenParser :: GenLanguageDef s u m -> GenTokenParser s u m
    """  #285 (line in Coconut source)
    ident_letter = asParsec(lang.identLetter)  #286 (line in Coconut source)
    op_letter = asParsec(lang.opLetter)  #287 (line in Coconut source)

    # white space and comments
    simple_space = skipMany1(satisfy(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace"))))  #290 (line in Coconut source)
    one_line_comment = _then(  #291 (line in Coconut source)
        try_(string(lang.commentLine)), skipMany(satisfy(((lambda _: _ != "\n") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != "\n")))))  #292 (line in Coconut source)
    start_end = "".join(dict.fromkeys(lang.commentEnd + lang.commentStart))  #294 (line in Coconut source)
    in_comment: Parsec = lazy(  #295 (line in Coconut source)
        lambda: in_comment_multi if lang.nestedComments else in_comment_single)  #296 (line in Coconut source)
    multi_line_comment = _then(try_(string(lang.commentStart)), in_comment)  #298 (line in Coconut source)
    in_comment_multi: Parsec = label(choice([  #299 (line in Coconut source)
        _then(try_(string(lang.commentEnd)), _unit),  #300 (line in Coconut source)
        _then(multi_line_comment, lazy(lambda: in_comment_multi)),  #301 (line in Coconut source)
        _then(skipMany1(noneOf(start_end)), lazy(lambda: in_comment_multi)),  #302 (line in Coconut source)
        _then(oneOf(start_end), lazy(lambda: in_comment_multi))]),  #303 (line in Coconut source)
        "end of comment")  #304 (line in Coconut source)
    in_comment_single: Parsec = label(choice([  #305 (line in Coconut source)
        _then(try_(string(lang.commentEnd)), _unit),  #306 (line in Coconut source)
        _then(skipMany1(noneOf(start_end)), lazy(lambda: in_comment_single)),  #307 (line in Coconut source)
        _then(oneOf(start_end), lazy(lambda: in_comment_single))]),  #308 (line in Coconut source)
        "end of comment")  #309 (line in Coconut source)
    no_line = not lang.commentLine  #310 (line in Coconut source)
    no_multi = not lang.commentStart  #311 (line in Coconut source)
    white_space = (  #312 (line in Coconut source)
        skipMany(label(simple_space, "")) if no_line and no_multi  #313 (line in Coconut source)
        else skipMany(label((_alt)(simple_space, multi_line_comment), "")) if no_line  #314 (line in Coconut source)
        else skipMany(label((_alt)(simple_space, one_line_comment), "")) if no_multi  #315 (line in Coconut source)
        else skipMany(  #316 (line in Coconut source)
            label(choice([simple_space, one_line_comment, multi_line_comment]), "")))  #317 (line in Coconut source)

    @_coconut_tco  #321 (line in Coconut source)
    def lexeme(p: T.Any) -> Parsec:  #321 (line in Coconut source)
        return _coconut_tail_call_of(_keep)(p, white_space)  #321 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexeme, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #321 (line in Coconut source)


    @_coconut_tco  #323 (line in Coconut source)
    def symbol(name: str) -> Parsec:  #323 (line in Coconut source)
        return _coconut_tail_call_of(lexeme)(string(name))  #323 (line in Coconut source)

    # identifiers and reserved words
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol, None, lambda: {"str": lambda: str, "Parsec": lambda: Parsec})  #323 (line in Coconut source)


    reserved_names = (  #326 (line in Coconut source)
        frozenset(lang.reservedNames)  #327 (line in Coconut source)
        if lang.caseSensitive  #328 (line in Coconut source)
        else frozenset((n.lower() for n in lang.reservedNames)))  #329 (line in Coconut source)

    def is_reserved_name(name: str) -> bool:  #332 (line in Coconut source)
        return ((name if lang.caseSensitive else name.lower()) in reserved_names)  #333 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_reserved_name, None, lambda: {"str": lambda: str, "bool": lambda: bool})  #332 (line in Coconut source)


    ident_parser = label(_cons_str(lang.identStart, many(ident_letter)), "identifier")  #336 (line in Coconut source)
    identifier = lexeme(  #337 (line in Coconut source)
        try_(  #338 (line in Coconut source)
            _bind(  #339 (line in Coconut source)
                ident_parser,  #340 (line in Coconut source)
                lambda name: unexpected("reserved word " + show(name)) if is_reserved_name(  #341 (line in Coconut source)
                    name  #342 (line in Coconut source)
                ) else _pure(name))))  #343 (line in Coconut source)

    @_coconut_tco  #348 (line in Coconut source)
    def case_string(name: str) -> Parsec:  #348 (line in Coconut source)
        if lang.caseSensitive:  #349 (line in Coconut source)
            return _coconut_tail_call_of(string)(name)  #349 (line in Coconut source)
        return _coconut_tail_call_of(_caseless)(name)  #349 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(case_string, None, lambda: {"str": lambda: str, "Parsec": lambda: Parsec})  #348 (line in Coconut source)


    @_coconut_tco  #352 (line in Coconut source)
    def reserved(name: str) -> Parsec:  #352 (line in Coconut source)
        return _coconut_tail_call_of(lexeme)(  #353 (line in Coconut source)
            try_(  #354 (line in Coconut source)
                _then(  #355 (line in Coconut source)
                    case_string(name),  #356 (line in Coconut source)
                    label(notFollowedBy(ident_letter), "end of " + show(name)))))  #357 (line in Coconut source)

    # operators
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reserved, None, lambda: {"str": lambda: str, "Parsec": lambda: Parsec})  #352 (line in Coconut source)


    oper = label(_cons_str(lang.opStart, many(op_letter)), "operator")  #363 (line in Coconut source)
    operator = lexeme(  #364 (line in Coconut source)
        try_(  #365 (line in Coconut source)
            _bind(  #366 (line in Coconut source)
                oper,  #367 (line in Coconut source)
                lambda name: unexpected(  #368 (line in Coconut source)
                    "reserved operator " + show(name)  #369 (line in Coconut source)
                ) if name in lang.reservedOpNames else _pure(name))))  #370 (line in Coconut source)

    @_coconut_tco  #375 (line in Coconut source)
    def reservedOp(name: str) -> Parsec:  #375 (line in Coconut source)
        return _coconut_tail_call_of(lexeme)(  #376 (line in Coconut source)
            try_(  #377 (line in Coconut source)
                _then(  #378 (line in Coconut source)
                    string(name), label(notFollowedBy(op_letter), "end of " + show(name)))))  #379 (line in Coconut source)

    # literals
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reservedOp, None, lambda: {"str": lambda: str, "Parsec": lambda: Parsec})  #375 (line in Coconut source)


    char_literal = label(  #385 (line in Coconut source)
        lexeme(  #386 (line in Coconut source)
            between(char("'"), label(char("'"), "end of character"), _character_char)),  #387 (line in Coconut source)
        "character")  #389 (line in Coconut source)
    string_literal = label(  #391 (line in Coconut source)
        lexeme(  #392 (line in Coconut source)
            _map(  #393 (line in Coconut source)
                _string_from_chars,  #394 (line in Coconut source)
                between(  #395 (line in Coconut source)
                    char('"'), label(char('"'), "end of string"), many(_string_char)))),  #396 (line in Coconut source)
        "literal string")  #400 (line in Coconut source)
    natural = label(lexeme(_nat), "natural")  #402 (line in Coconut source)
    integer = label(lexeme(_bind(lexeme(_sign), lambda f: _map(f, _nat))), "integer")  #403 (line in Coconut source)
    float_ = label(lexeme(_floating), "float")  #404 (line in Coconut source)
    natural_or_float = label(lexeme(_nat_float), "number")  #405 (line in Coconut source)

    # punctuation
    @_coconut_tco  #408 (line in Coconut source)
    def parens(p: T.Any) -> Parsec:  #408 (line in Coconut source)
        return _coconut_tail_call_of(between)(symbol("("), symbol(")"), p)  #408 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #408 (line in Coconut source)


    @_coconut_tco  #410 (line in Coconut source)
    def braces(p: T.Any) -> Parsec:  #410 (line in Coconut source)
        return _coconut_tail_call_of(between)(symbol("{"), symbol("}"), p)  #410 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(braces, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #410 (line in Coconut source)


    @_coconut_tco  #412 (line in Coconut source)
    def angles(p: T.Any) -> Parsec:  #412 (line in Coconut source)
        return _coconut_tail_call_of(between)(symbol("<"), symbol(">"), p)  #412 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(angles, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #412 (line in Coconut source)


    @_coconut_tco  #414 (line in Coconut source)
    def brackets(p: T.Any) -> Parsec:  #414 (line in Coconut source)
        return _coconut_tail_call_of(between)(symbol("["), symbol("]"), p)  #414 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(brackets, None, lambda: {"T": lambda: T, "Parsec": lambda: Parsec})  #414 (line in Coconut source)


    semi = symbol(";")  #416 (line in Coconut source)
    comma = symbol(",")  #417 (line in Coconut source)

    return GenTokenParser(  #419 (line in Coconut source)
        identifier=identifier,  #420 (line in Coconut source)
        reserved=reserved,  #421 (line in Coconut source)
        operator=operator,  #422 (line in Coconut source)
        reservedOp=reservedOp,  #423 (line in Coconut source)
        charLiteral=char_literal,  #424 (line in Coconut source)
        stringLiteral=string_literal,  #425 (line in Coconut source)
        natural=natural,  #426 (line in Coconut source)
        integer=integer,  #427 (line in Coconut source)
        float=float_,  #428 (line in Coconut source)
        naturalOrFloat=natural_or_float,  #429 (line in Coconut source)
        decimal=_decimal,  #430 (line in Coconut source)
        hexadecimal=_hexadecimal,  #431 (line in Coconut source)
        octal=_octal,  #432 (line in Coconut source)
        symbol=symbol,  #433 (line in Coconut source)
        lexeme=lexeme,  #434 (line in Coconut source)
        whiteSpace=white_space,  #435 (line in Coconut source)
        parens=parens,  #436 (line in Coconut source)
        braces=braces,  #437 (line in Coconut source)
        angles=angles,  #438 (line in Coconut source)
        brackets=brackets,  #439 (line in Coconut source)
        squares=brackets,  #440 (line in Coconut source)
        semi=semi,  #441 (line in Coconut source)
        comma=comma,  #442 (line in Coconut source)
        colon=symbol(":"),  #443 (line in Coconut source)
        dot=symbol("."),  #444 (line in Coconut source)
        semiSep=lambda p: sepBy(p, semi),  #445 (line in Coconut source)
        semiSep1=lambda p: sepBy1(p, semi),  #446 (line in Coconut source)
        commaSep=lambda p: sepBy(p, comma),  #447 (line in Coconut source)
        commaSep1=lambda p: sepBy1(p, comma))  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeTokenParser)  #282 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def _caseless(name: str) -> Parsec:  #452 (line in Coconut source)
    """name, matched without regard to case (returning name itself)."""  #453 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(_then, {1: _pure(name)}, 2, ())))(reduce(  #454 (line in Coconut source)
        lambda acc, c: _then(acc, label(satisfy(((lambda _: _.lower() == c.lower()) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _.lower() == c.lower()))), show(c))),  #455 (line in Coconut source)
        name,  #456 (line in Coconut source)
        _unit))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caseless)  #452 (line in Coconut source)


__all__ = [  #461 (line in Coconut source)
    "LanguageDef",  #462 (line in Coconut source)
    "GenLanguageDef",  #463 (line in Coconut source)
    "GenTokenParser",  #464 (line in Coconut source)
    "TokenParser",  #465 (line in Coconut source)
    "makeTokenParser"]  #466 (line in Coconut source)
