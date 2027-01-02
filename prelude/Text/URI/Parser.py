#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd2d5a8bd

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/URI/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.URI.Parser: URIs with Text.Megaparsec, from text or bytes, by one grammar, which
RFC 3986 has.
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from urllib.parse import unquote_to_bytes as _unquote  #8 (line in Coconut source)

from prelude.base.classes import liftA2  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #12 (line in Coconut source)
from prelude.base.types import either  #13 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.Data.Bifunctor import first  #14 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #15 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #16 (line in Coconut source)
from prelude.Data.Maybe import isJust  #16 (line in Coconut source)
from prelude.Text.Megaparsec import choice  #17 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #17 (line in Coconut source)
from prelude.Text.Megaparsec import failure  #17 (line in Coconut source)
from prelude.Text.Megaparsec import getOffset  #17 (line in Coconut source)
from prelude.Text.Megaparsec import label  #17 (line in Coconut source)
from prelude.Text.Megaparsec import lookAhead  #17 (line in Coconut source)
from prelude.Text.Megaparsec import many  #17 (line in Coconut source)
from prelude.Text.Megaparsec import match_  #17 (line in Coconut source)
from prelude.Text.Megaparsec import notFollowedBy  #17 (line in Coconut source)
from prelude.Text.Megaparsec import option  #17 (line in Coconut source)
from prelude.Text.Megaparsec import optional  #17 (line in Coconut source)
from prelude.Text.Megaparsec import parseError  #17 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #17 (line in Coconut source)
from prelude.Text.Megaparsec import runParser  #17 (line in Coconut source)
from prelude.Text.Megaparsec import satisfy  #17 (line in Coconut source)
from prelude.Text.Megaparsec import sepBy1  #17 (line in Coconut source)
from prelude.Text.Megaparsec import setOffset  #17 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhile1P  #17 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhileP  #17 (line in Coconut source)
from prelude.Text.Megaparsec import try_  #17 (line in Coconut source)
from prelude.Text.Megaparsec import unexpected  #17 (line in Coconut source)
from prelude.Text.Megaparsec.Byte import char as byteChar  #22 (line in Coconut source)
from prelude.Text.Megaparsec.Byte import hexDigitChar as byteHexDigit  #22 (line in Coconut source)
from prelude.Text.Megaparsec.Byte import string as byteString  #22 (line in Coconut source)
from prelude.Text.Megaparsec.Byte.Lexer import decimal as byteDecimal  #25 (line in Coconut source)
from prelude.Text.Megaparsec.Char import char as textChar  #26 (line in Coconut source)
from prelude.Text.Megaparsec.Char import hexDigitChar  #26 (line in Coconut source)
from prelude.Text.Megaparsec.Char import string  #26 (line in Coconut source)
from prelude.Text.Megaparsec.Char.Lexer import decimal  #27 (line in Coconut source)
from prelude.Text.Megaparsec.Error import Label  #28 (line in Coconut source)
from prelude.Text.Megaparsec.Error import Tokens  #28 (line in Coconut source)
from prelude.Text.Megaparsec.Error import TrivialError  #28 (line in Coconut source)
from prelude.Text.URI.Escaping import DELIMITERS  #29 (line in Coconut source)
from prelude.Text.URI.Escaping import UNRESERVED  #29 (line in Coconut source)
from prelude.Text.URI.Types import AnyQueryParam  #30 (line in Coconut source)
from prelude.Text.URI.Types import Authority  #30 (line in Coconut source)
from prelude.Text.URI.Types import Fragment  #30 (line in Coconut source)
from prelude.Text.URI.Types import Host  #30 (line in Coconut source)
from prelude.Text.URI.Types import isHostName  #30 (line in Coconut source)
from prelude.Text.URI.Types import ParseException  #30 (line in Coconut source)
from prelude.Text.URI.Types import ParseExceptionBs  #30 (line in Coconut source)
from prelude.Text.URI.Types import parsedRText  #30 (line in Coconut source)
from prelude.Text.URI.Types import Password  #30 (line in Coconut source)
from prelude.Text.URI.Types import PathPiece  #30 (line in Coconut source)
from prelude.Text.URI.Types import QueryFlag  #30 (line in Coconut source)
from prelude.Text.URI.Types import QueryKey  #30 (line in Coconut source)
from prelude.Text.URI.Types import QueryParam  #30 (line in Coconut source)
from prelude.Text.URI.Types import QueryValue  #30 (line in Coconut source)
from prelude.Text.URI.Types import RText  #30 (line in Coconut source)
from prelude.Text.URI.Types import RTextLabel  #30 (line in Coconut source)
from prelude.Text.URI.Types import Scheme  #30 (line in Coconut source)
from prelude.Text.URI.Types import unRText  #30 (line in Coconut source)
from prelude.Text.URI.Types import URI  #30 (line in Coconut source)
from prelude.Text.URI.Types import UserInfo  #30 (line in Coconut source)
from prelude.Text.URI.Types import Username  #30 (line in Coconut source)


class _Input(_coconut.NamedTuple("_Input", [("char", '_coconut.typing.Callable[[int], Parsec[T.Any]]'), ("string", '_coconut.typing.Callable[[str], Parsec[T.Any]]'), ("hexDigit", 'Parsec[T.Any]'), ("decimal", 'Parsec[int]'), ("code", '_coconut.typing.Callable[[T.Any], int]'), ("encode", '_coconut.typing.Callable[[T.Any], bytes]'), ("tokens", '_coconut.typing.Callable[[str], T.Any]')])):  #37 (line in Coconut source)
    """What's different between parsing text and bytes."""  #46 (line in Coconut source)


    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('char', 'string', 'hexDigit', 'decimal', 'code', 'encode', 'tokens')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        char: _coconut.typing.Callable[[int], Parsec[T.Any]]  #37 (line in Coconut source)
        string: _coconut.typing.Callable[[str], Parsec[T.Any]]  #37 (line in Coconut source)
        hexDigit: Parsec[T.Any]  #37 (line in Coconut source)
        decimal: Parsec[int]  #37 (line in Coconut source)
        code: _coconut.typing.Callable[[T.Any], int]  #37 (line in Coconut source)
        encode: _coconut.typing.Callable[[T.Any], bytes]  #37 (line in Coconut source)
        tokens: _coconut.typing.Callable[[str], T.Any]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (char, string, hexDigit, decimal, code, encode, tokens,) = _coconut.data_field_getters(7)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('char', 'string', 'hexDigit', 'decimal', 'code', 'encode', 'tokens'))  #37 (line in Coconut source)

_TEXT = _Input(  #49 (line in Coconut source)
    _coconut_base_compose(chr, (textChar, 0, False)), string, hexDigitChar, decimal, ord, ((lambda _coconut_obj: _coconut_obj.encode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-8")), ident)  #50 (line in Coconut source)
_BYTES = _Input(  #52 (line in Coconut source)
    byteChar,  #53 (line in Coconut source)
    _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.encode("ascii")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "ascii")), (byteString, 0, False)),  #54 (line in Coconut source)
    byteHexDigit,  #55 (line in Coconut source)
    byteDecimal,  #56 (line in Coconut source)
    ident,  #57 (line in Coconut source)
    ident,  #58 (line in Coconut source)
    ((lambda _coconut_obj: _coconut_obj.encode("ascii")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "ascii")))  #59 (line in Coconut source)

_LETTERS: T.FrozenSet[int] = frozenset(  #62 (line in Coconut source)
    b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz")  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
_LETTERS_AND_DIGITS: T.FrozenSet[int] = _LETTERS | set(b"0123456789")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)

#: what can be in the first piece of a path without a scheme, a user's name and
#: password, and an address in brackets (before anything is decoded)
_SEGMENT: T.FrozenSet[int] = UNRESERVED | DELIMITERS | set(b"@%")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
_USER: T.FrozenSet[int] = UNRESERVED | DELIMITERS | set(b":%")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
_ADDRESS: T.FrozenSet[int] = UNRESERVED | DELIMITERS | set(b":")  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)

_MAX_PORT = 2**64 - 1  #73 (line in Coconut source)


def _hex_byte(high: int, low: int) -> int:  #76 (line in Coconut source)
    return int(chr(high) + chr(low), 16)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hex_byte)  #76 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _grammar(inp: _Input) -> Parsec[URI]:  #79 (line in Coconut source)
    """A URI, whose characters are all parsed as the numbers of bytes."""  #80 (line in Coconut source)

    @_coconut_tco  #82 (line in Coconut source)
    def one_of(name: str, allowed: T.FrozenSet[int]) -> Parsec[int]:  #82 (line in Coconut source)
        return _coconut_tail_call_of(label(name, satisfy(lambda tok: inp.code(tok) in allowed)).__fmap__)(inp.code)  #83 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(one_of, None, lambda: {"str": lambda: str, "T": lambda: T, "int": lambda: int, "Parsec": lambda: Parsec})  #82 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def char(x: str) -> Parsec[int]:  #85 (line in Coconut source)
        return _coconut_tail_call_of(inp.char(ord(x)).__fmap__)(inp.code)  #85 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(char, None, lambda: {"str": lambda: str, "Parsec": lambda: Parsec, "int": lambda: int})  #85 (line in Coconut source)


    def among(allowed: T.FrozenSet[int]) -> _coconut.typing.Callable[[T.Any], bool]:  #87 (line in Coconut source)
        return (lambda tok: inp.code(tok) in allowed)  #88 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(among, None, lambda: {"T": lambda: T, "int": lambda: int, "_coconut": lambda: _coconut, "bool": lambda: bool})  #87 (line in Coconut source)


    @do  #91 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"RTextLabel": lambda: not TYPE_CHECKING and  #92 (line in Coconut source)
        RTextLabel, "str": lambda: not TYPE_CHECKING and  #93 (line in Coconut source)
        str, "Parsec": lambda: not TYPE_CHECKING and Parsec, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and  #94 (line in Coconut source)
        T})  #97 (line in Coconut source)
    async def text(  #92 (line in Coconut source)
        part: RTextLabel,  #93 (line in Coconut source)
        name: str,  #94 (line in Coconut source)
        p: Parsec[_coconut.typing.Sequence[int]],  #95 (line in Coconut source)
        decoded: _coconut.typing.Optional[int]=None  #96 (line in Coconut source)
        ) -> Parsec[T.Any]:  #97 (line in Coconut source)
        """Some part of the URI, from its bytes, which have to be UTF-8."""  #98 (line in Coconut source)
        start = await getOffset  #99 (line in Coconut source)
        toks, codes = await match_(p)  #100 (line in Coconut source)
        found = safe_call(bytes(codes).decode, "utf-8")  #101 (line in Coconut source)
        if found.result is None:  #102 (line in Coconut source)
            return parseError(TrivialError(  #103 (line in Coconut source)
                start,  #104 (line in Coconut source)
                Just(Tokens(toks)),  #105 (line in Coconut source)
                _coconut.frozenset([Label(name + " that can be decoded as UTF-8")])))  #106 (line in Coconut source)
        spelling = None if len(toks) == len(codes) else inp.encode(toks)  #108 (line in Coconut source)
        return maybe(  #109 (line in Coconut source)
            failure(nothing, ()),  #110 (line in Coconut source)
            pure,  #111 (line in Coconut source)
            parsedRText(part, decoded, spelling, found.result))  #112 (line in Coconut source)


    hex_digit = inp.hexDigit.__fmap__(inp.code)  #115 (line in Coconut source)
    percent = (_coconut_op_U2a_U3e)(char("%"), liftA2(_hex_byte, hex_digit, hex_digit))  #116 (line in Coconut source)
    unreserved = one_of("unreserved character", UNRESERVED)  #117 (line in Coconut source)
    delimiter = one_of("sub-delimiter", DELIMITERS)  #118 (line in Coconut source)
    in_path = choice([unreserved, percent, delimiter, char(":"), char("@")])  #119 (line in Coconut source)
    in_query = choice([  #120 (line in Coconut source)
        unreserved,  #121 (line in Coconut source)
        percent,  #122 (line in Coconut source)
        char("+").__fmap__(const(ord(" "))),  #123 (line in Coconut source)
        one_of("sub-delimiter", DELIMITERS - set(b"+&=")),  #124 (line in Coconut source)
        char(":"),  #125 (line in Coconut source)
        char("@"),  #126 (line in Coconut source)
        char("/"),  #127 (line in Coconut source)
        char("?")])  #128 (line in Coconut source)

    @do  #131 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Parsec": lambda: not TYPE_CHECKING and Parsec, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int})  #132 (line in Coconut source)
    async def scheme_name() -> Parsec[_coconut.typing.Sequence[int]]:  #132 (line in Coconut source)
        start = await one_of("ASCII alpha character", _LETTERS)  #133 (line in Coconut source)
        rest = await many(choice([  #134 (line in Coconut source)
            one_of("ASCII alpha-numeric character", _LETTERS_AND_DIGITS),  #135 (line in Coconut source)
            char("+"),  #136 (line in Coconut source)
            char("-"),  #137 (line in Coconut source)
            char(".")]))  #138 (line in Coconut source)
        return pure([start, *rest])  #140 (line in Coconut source)


    @do  #142 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Parsec": lambda: not TYPE_CHECKING and Parsec, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int})  #143 (line in Coconut source)
    async def address() -> Parsec[_coconut.typing.Sequence[int]]:  #143 (line in Coconut source)
        """An address in brackets."""  #144 (line in Coconut source)
        start = await getOffset  #145 (line in Coconut source)
        toks, _ = await match_((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #146 (line in Coconut source)
            char("["), takeWhile1P(nothing, among(_ADDRESS))), char("]")))  #147 (line in Coconut source)
        codes = [inp.code(tok) for tok in toks]  #149 (line in Coconut source)
        if isHostName(bytes(codes).decode("ascii")):  #150 (line in Coconut source)
            return pure(codes)  #151 (line in Coconut source)
        await setOffset(start + 1)  #152 (line in Coconut source)
        return failure(Just(Tokens(toks[1:-1])), [Label("valid IPv6 address"),])  #153 (line in Coconut source)


    @do  #155 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Parsec": lambda: not TYPE_CHECKING and Parsec, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int})  #156 (line in Coconut source)
    async def host_name() -> Parsec[_coconut.typing.Sequence[int]]:  #156 (line in Coconut source)
        parts = await sepBy1(many(choice([percent, unreserved, delimiter])), char("."))  #157 (line in Coconut source)
        return pure([*parts[0], *(x for part in parts[1:] for x in (ord("."), *part))])  #158 (line in Coconut source)


    @do  #160 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Parsec": lambda: not TYPE_CHECKING and Parsec, "UserInfo": lambda: not TYPE_CHECKING and UserInfo})  #161 (line in Coconut source)
    async def user_info() -> Parsec[UserInfo]:  #161 (line in Coconut source)
        await label("username", try_(lookAhead((_coconut_op_U2a_U3e)(  #162 (line in Coconut source)
            takeWhileP(nothing, among(_USER)), char("@")))))  #163 (line in Coconut source)
        username = await text(Username(), "username", label(  #165 (line in Coconut source)
            "username", many(choice([unreserved, percent, delimiter]))))  #166 (line in Coconut source)
        password = await optional((_coconut_op_U2a_U3e)(char(":"), text(Password(), "password", many(  #168 (line in Coconut source)
            choice([unreserved, percent, delimiter, char(":")])))))  #169 (line in Coconut source)
        await char("@")  #171 (line in Coconut source)
        return pure(UserInfo(username, password))  #172 (line in Coconut source)


    @do  #174 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Parsec": lambda: not TYPE_CHECKING and Parsec, "int": lambda: not TYPE_CHECKING and int})  #175 (line in Coconut source)
    async def port() -> Parsec[int]:  #175 (line in Coconut source)
        start = await getOffset  #176 (line in Coconut source)
        toks, number = await match_(inp.decimal)  #177 (line in Coconut source)
        if number <= _MAX_PORT:  #178 (line in Coconut source)
            return pure(number)  #179 (line in Coconut source)
        await setOffset(start)  #180 (line in Coconut source)
        return failure(  #181 (line in Coconut source)
            Just(Tokens(toks)), [Label(f"port number from 0 to {_MAX_PORT}"),])  #182 (line in Coconut source)


    @do  #185 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Parsec": lambda: not TYPE_CHECKING and Parsec, "Authority": lambda: not TYPE_CHECKING and Authority})  #186 (line in Coconut source)
    async def authority() -> Parsec[Authority]:  #186 (line in Coconut source)
        await inp.string("//")  #187 (line in Coconut source)
        user = await optional(user_info())  #188 (line in Coconut source)
        host = await text(Host(), "host", choice([try_(address()), host_name()]))  #189 (line in Coconut source)
        number = await optional((_coconut_op_U2a_U3e)(char(":"), optional(port())))  #190 (line in Coconut source)
        return pure(Authority(user, host, maybe(nothing, ident, number)))  #191 (line in Coconut source)


    @_coconut_tco  #193 (line in Coconut source)
    def piece(decoded: _coconut.typing.Optional[int]=None) -> Parsec[RText[PathPiece]]:  #193 (line in Coconut source)
        return _coconut_tail_call_of(text)(PathPiece(), "path piece", label("path piece", many(in_path)), decoded)  #194 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(piece, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "Parsec": lambda: Parsec, "RText": lambda: RText, "PathPiece": lambda: PathPiece})  #193 (line in Coconut source)


    @do  #196 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"bool": lambda: not TYPE_CHECKING and bool, "Parsec": lambda: not TYPE_CHECKING and  #197 (line in Coconut source)
        Parsec, "_coconut": lambda: not TYPE_CHECKING and _coconut, "RText": lambda: not TYPE_CHECKING and RText, "PathPiece": lambda: not TYPE_CHECKING and PathPiece})  #200 (line in Coconut source)
    async def path(  #197 (line in Coconut source)
        has_scheme: bool,  #198 (line in Coconut source)
        has_authority: bool  #199 (line in Coconut source)
        ) -> Parsec[(_coconut.typing.Tuple[bool, _coconut.typing.Sequence[RText[PathPiece]]])]:  #200 (line in Coconut source)
        """Whether the path starts with a slash, and the pieces after that."""  #201 (line in Coconut source)
        two = await lookAhead(option(False, inp.string("//").__fmap__(const(True))))  #202 (line in Coconut source)
        if two and not has_authority:  #203 (line in Coconut source)
            await unexpected(Tokens(inp.tokens("//")))  #204 (line in Coconut source)
        slash = await option(False, char("/").__fmap__(const(True)))  #205 (line in Coconut source)
        relative = not (has_scheme or has_authority or slash)  #206 (line in Coconut source)
        if relative:  #207 (line in Coconut source)
            await lookAhead((_coconut_op_U2a_U3e)(  #208 (line in Coconut source)
                takeWhileP(nothing, among(_SEGMENT)), notFollowedBy(char(":"))))  #209 (line in Coconut source)
        if has_authority and not slash:  #211 (line in Coconut source)
            return pure((False, ()))  #212 (line in Coconut source)
        begin = await piece(ord(":") if relative else None)  #213 (line in Coconut source)
        rest = await many((_coconut_op_U2a_U3e)(char("/"), piece()))  #214 (line in Coconut source)
        found = (begin, *rest)  #215 (line in Coconut source)
        return pure((slash, found if slash or any(map(unRText, found)) else ()))  #216 (line in Coconut source)


    @do  #218 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Parsec": lambda: not TYPE_CHECKING and Parsec, "AnyQueryParam": lambda: not TYPE_CHECKING and AnyQueryParam})  #219 (line in Coconut source)
    async def param() -> Parsec[AnyQueryParam]:  #219 (line in Coconut source)
        key = await text(QueryKey(), "query key", many(in_query))  #220 (line in Coconut source)
        value = await optional((_coconut_op_U2a_U3e)(char("="), text(  #221 (line in Coconut source)
            QueryValue(), "query value", many(choice([in_query, char("=")])))))  #222 (line in Coconut source)
        return pure(maybe(QueryFlag(key), lambda x: QueryParam(key, x), value))  #224 (line in Coconut source)


    fragment = (_coconut_op_U2a_U3e)(char("#"), text(Fragment(), "fragment", many(  #226 (line in Coconut source)
        label("fragment character", choice([in_path, char("/"), char("?")])))))  #227 (line in Coconut source)
    query = (_coconut_op_U2a_U3e)(char("?"), sepBy1(label("query parameter", param()), char("&")))  #229 (line in Coconut source)

    @do  #231 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Parsec": lambda: not TYPE_CHECKING and Parsec, "URI": lambda: not TYPE_CHECKING and URI})  #232 (line in Coconut source)
    async def uri() -> Parsec[URI]:  #232 (line in Coconut source)
        scheme = await optional(  #233 (line in Coconut source)
            try_((_coconut_op_U3c_U2a)(text(Scheme(), "scheme", scheme_name()), char(":"))))  #234 (line in Coconut source)
        found = await optional(authority())  #236 (line in Coconut source)
        absolute, parts = await path(isJust(scheme), isJust(found))  #237 (line in Coconut source)
        params = await option((), query)  #238 (line in Coconut source)
        last = await optional(fragment)  #239 (line in Coconut source)
        return pure(URI(  #240 (line in Coconut source)
            scheme, maybe(Left(absolute), Right, found), parts, tuple(params), last))  #241 (line in Coconut source)


    return _coconut_tail_call_of(uri)()  #244 (line in Coconut source)


#: parser :: MonadParsec e Text m => m URI
#: -- a URI in other text, which goes on for as long as it can
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grammar)  #79 (line in Coconut source)


parser: Parsec[URI] = _grammar(_TEXT)  #249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #249 (line in Coconut source)

#: parserBs :: MonadParsec e ByteString m => m URI
parserBs: Parsec[URI] = _grammar(_BYTES)  #252 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #252 (line in Coconut source)


# Most URIs are right, and a regular expression finds their parts much faster. It only
# answers for those: the grammar says what's wrong with the others.

_CHARACTER = r"[A-Za-z0-9._~!$&'()*+,;=-]|%[0-9A-Fa-f]{2}"  #258 (line in Coconut source)
_URI = _re.compile(fr"""
    (?: ([A-Za-z][A-Za-z0-9+.-]*) : )?
    (?: (//)
        (?: ((?:{_CHARACTER})*) (?: : ((?:{_CHARACTER}|:)*) )? @ )?
        ((?:{_CHARACTER})* | \[[^]\[/?\#@]*\])
        (?: : ([0-9]*) )?
        (?= [/?\#] | \Z )
    )?
    ((?:{_CHARACTER}|[:@/])*)
    (?: \? ((?:{_CHARACTER}|[:@/?])*) )?
    (?: \# ((?:{_CHARACTER}|[:@/?])*) )?
""", _re.VERBOSE)  #270 (line in Coconut source)


def _quickly(text: str) -> _coconut.typing.Optional[URI]:  #273 (line in Coconut source)
    """A URI from text, or None if there's something wrong with it, or might be."""  #274 (line in Coconut source)
    found = _URI.fullmatch(text)  #275 (line in Coconut source)
    if found is None:  #276 (line in Coconut source)
        return None  #277 (line in Coconut source)
    scheme, slashes, user, password, host, port, path, query, fragment = found.groups()  #278 (line in Coconut source)
    first_piece = path.split("/", 1)[0]  #279 (line in Coconut source)
    relative = scheme is None and slashes is None and not path.startswith("/")  #280 (line in Coconut source)
    if slashes is None and path.startswith("//") or relative and ":" in first_piece:  #281 (line in Coconut source)
        return None  #282 (line in Coconut source)
    return safe_call(  #283 (line in Coconut source)
        _from_parts, scheme, slashes, user, password, host, port, path, query, fragment  #284 (line in Coconut source)
        ).result  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quickly)  #273 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def _from_parts(  #288 (line in Coconut source)
    scheme: _coconut.typing.Optional[str],  #289 (line in Coconut source)
    slashes: _coconut.typing.Optional[str],  #290 (line in Coconut source)
    user: _coconut.typing.Optional[str],  #291 (line in Coconut source)
    password: _coconut.typing.Optional[str],  #292 (line in Coconut source)
    host: str,  #293 (line in Coconut source)
    port: _coconut.typing.Optional[str],  #294 (line in Coconut source)
    path: str,  #295 (line in Coconut source)
    query: _coconut.typing.Optional[str],  #296 (line in Coconut source)
    fragment: _coconut.typing.Optional[str]  #297 (line in Coconut source)
    ) -> URI:  #298 (line in Coconut source)
    """A URI from its parts. This raises an exception if one of them isn't allowed."""  #299 (line in Coconut source)
    authority = None if slashes is None else Authority(  #300 (line in Coconut source)
        nothing if user is None else Just(  #301 (line in Coconut source)
            UserInfo(_part(Username(), user), _maybe_part(Password(), password))),  #302 (line in Coconut source)
        _part(Host(), host),  #304 (line in Coconut source)
        Just(_port(port)) if port else nothing)  #305 (line in Coconut source)
    absolute = path.startswith("/")  #307 (line in Coconut source)
    first_piece, *rest = (path[1:] if absolute else path).split("/")  #308 (line in Coconut source)
    relative = scheme is None and slashes is None and not absolute  #309 (line in Coconut source)
    pieces = (  #310 (line in Coconut source)
        _part(PathPiece(), first_piece, ord(":") if relative else None),  #311 (line in Coconut source)
        *map(_coconut_partial(_part, PathPiece()), rest))  #312 (line in Coconut source)
    return _coconut_tail_call_of(URI)(  #314 (line in Coconut source)
        _maybe_part(Scheme(), scheme),  #315 (line in Coconut source)
        Left(absolute) if authority is None else Right(authority),  #316 (line in Coconut source)
        pieces if path else (),  #317 (line in Coconut source)
        [] if query is None else map(_param, query.split("&")),  #318 (line in Coconut source)
        _maybe_part(Fragment(), fragment))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_parts)  #288 (line in Coconut source)


def _port(digits: str) -> int:  #323 (line in Coconut source)
    number = int(digits)  #324 (line in Coconut source)
    assert number <= _MAX_PORT, number  #325 (line in Coconut source)
    return number  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_port)  #323 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def _maybe_part(part: RTextLabel, spelling: _coconut.typing.Optional[str]) -> Maybe[RText[T.Any]]:  #329 (line in Coconut source)
    if spelling is None:  #330 (line in Coconut source)
        return nothing  #330 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_part(part, spelling))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_part)  #329 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def _part(  #333 (line in Coconut source)
    part: RTextLabel,  #334 (line in Coconut source)
    spelling: str,  #335 (line in Coconut source)
    decoded: _coconut.typing.Optional[int]=None,  #336 (line in Coconut source)
    spaced: _coconut.typing.Optional[str]=None  #337 (line in Coconut source)
    ) -> RText[T.Any]:  #338 (line in Coconut source)
    """Some part of a URI, whose spaces might have been plus signs."""  #339 (line in Coconut source)
    plain = spelling if spaced is None else spaced  #340 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(  #341 (line in Coconut source)
        parsedRText(  #342 (line in Coconut source)
            part, decoded, spelling.encode("ascii"), _unquote(plain).decode("utf-8"))  #343 (line in Coconut source)
        if "%" in spelling  #345 (line in Coconut source)
        else parsedRText(part, decoded, None, plain))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part)  #333 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def _param(param: str) -> AnyQueryParam:  #350 (line in Coconut source)
    key, equals, value = param.partition("=")  #351 (line in Coconut source)
    known = _part(QueryKey(), key, spaced=key.replace("+", " "))  #352 (line in Coconut source)
    if equals:  #355 (line in Coconut source)
        return _coconut_tail_call_of(QueryParam)(known, _part(QueryValue(), value, spaced=value.replace("+", " ")))  #354 (line in Coconut source)
    return _coconut_tail_call_of(QueryFlag)(known)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param)  #350 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def parseURI(text: str) -> Either[ParseException, URI]:  #360 (line in Coconut source)
    """All of a text as a URI, or why it isn't one."""  #361 (line in Coconut source)
    found = _quickly(text)  #362 (line in Coconut source)
    if found is None:  #365 (line in Coconut source)
        return _coconut_tail_call_of(first)(ParseException, runParser((_coconut_op_U3c_U2a)(parser, eof), "", text))  #364 (line in Coconut source)
    return _coconut_tail_call_of(Right)(found)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseURI)  #360 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def parseURIBs(text: bytes) -> Either[ParseException, URI]:  #370 (line in Coconut source)
    """All of some bytes as a URI, or why they aren't one."""  #371 (line in Coconut source)
    found = _quickly(text.decode("ascii")) if text.isascii() else None  #372 (line in Coconut source)
    if found is None:  #375 (line in Coconut source)
        return _coconut_tail_call_of(first)(ParseExceptionBs, runParser((_coconut_op_U3c_U2a)(parserBs, eof), "", text))  #374 (line in Coconut source)
    return _coconut_tail_call_of(Right)(found)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseURIBs)  #370 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def mkURI(text: str) -> T.Any:  #380 (line in Coconut source)
    """
    mkURI :: MonadThrow m => Text -> m URI
    -- throws a ParseException, which says what's wrong with the text
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, pure, parseURI(text))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkURI)  #380 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def mkURIBs(text: bytes) -> T.Any:  #388 (line in Coconut source)
    """
    mkURIBs :: MonadThrow m => ByteString -> m URI
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwM, pure, parseURIBs(text))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkURIBs)  #388 (line in Coconut source)


__all__ = [  #395 (line in Coconut source)
    "mkURI",  #396 (line in Coconut source)
    "mkURIBs",  #397 (line in Coconut source)
    "parser",  #398 (line in Coconut source)
    "parserBs",  #399 (line in Coconut source)
    "parseURI",  #400 (line in Coconut source)
    "parseURIBs"]  #401 (line in Coconut source)
