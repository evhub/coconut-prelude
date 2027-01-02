#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6bb4f490

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Email/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Email.Parser (from the email-validate package): a parser of e-mail
addresses, as in RFC 5322 (with its obsolete forms), and how long they can be.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U24_U3e  #11 (line in Coconut source)
from prelude.base.read import reads  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import Parser  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import char  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import endOfInput  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import inClass  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import isAlpha_ascii  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import lazy  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import many_  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import _coconut_op_U3c_U3f_U3e  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import option  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import parseOnly  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import satisfy  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import sepBy1  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import skipMany  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import skipMany1  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import string  #15 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import takeWhile1  #15 (line in Coconut source)
from prelude.Text.StringLike import castString  #33 (line in Coconut source)


@deriving(Ord)  #36 (line in Coconut source)
class EmailAddress(_coconut.NamedTuple("EmailAddress", [("localPart", 'bytes'), ("domainPart", 'bytes')])):  #37 (line in Coconut source)
    """
    data EmailAddress = EmailAddress ByteString ByteString
    -- an address, as what's before its @ and what's after it. This doesn't
    --  check that they're valid: Text.Email.Validate's functions do.
    """  #42 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('localPart', 'domainPart')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        localPart: bytes  #37 (line in Coconut source)
        domainPart: bytes  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (localPart, domainPart,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

    def toByteString(self) -> bytes:  #43 (line in Coconut source)
        return self.localPart + b"@" + self.domainPart  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __str__(self) -> str:  #45 (line in Coconut source)
        return _coconut_tail_call_of(castString)(str, self.toByteString())  #45 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #47 (line in Coconut source)
        return (_coconut_left_section(_coconut.operator.add, show(self.toByteString())))  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[EmailAddress, str])]:  #50 (line in Coconut source)
        return [(address.x, rest)  #51 (line in Coconut source)
            for text, rest in reads(s)  #52 (line in Coconut source)
            if (_coconut.isinstance)(text, (str, bytes))  #53 (line in Coconut source)
            for address in [parseOnly((_coconut_op_U3c_U2a)(addrSpec, endOfInput), castString(bytes, text)),] if  #54 (line in Coconut source)
            (isinstance)(address, Right)]  #55 (line in Coconut source)


    #: unsafeEmailAddress :: ByteString -> ByteString -> EmailAddress
    #: -- an address that has already been checked, such as one from a database

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('localPart', 'domainPart'))  #50 (line in Coconut source)

unsafeEmailAddress = EmailAddress  #61 (line in Coconut source)

#: toByteString :: EmailAddress -> ByteString
toByteString = ((lambda _coconut_obj: _coconut_obj.toByteString()) if TYPE_CHECKING else _coconut.operator.methodcaller("toByteString"))  #64 (line in Coconut source)

#: localPart :: EmailAddress -> ByteString
localPart = ((lambda _coconut_obj: _coconut_obj.localPart) if TYPE_CHECKING else _coconut.operator.attrgetter("localPart"))  #67 (line in Coconut source)

#: domainPart :: EmailAddress -> ByteString
domainPart = ((lambda _coconut_obj: _coconut_obj.domainPart) if TYPE_CHECKING else _coconut.operator.attrgetter("domainPart"))  #70 (line in Coconut source)


# Comments and white space:


@_coconut_tco  #76 (line in Coconut source)
def _optional(p: Parser[T.Any]) -> Parser[Unit]:  #76 (line in Coconut source)
    """What there might be; if there is, it's left out."""  #77 (line in Coconut source)
    return _coconut_tail_call_of(option)((), (_coconut_op_U24_U3e)(p, ()))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #76 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def _between1(around: Parser[T.Any], p: Parser[_coconut_typevar_A_0]) -> Parser[_coconut_typevar_A_0]:  #81 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))((_coconut_op_U2a_U3e)(around, p), around)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between1)  #81 (line in Coconut source)


_is_alpha_num = lambda c: c in "0123456789" or isAlpha_ascii(c)  #85 (line in Coconut source)
_is_control = inClass("\x01-\x08\x0b-\x0c\x0e-\x1f\x7f")  #86 (line in Coconut source)
_is_comment_text = inClass("\x21-\x27\x2a-\x5b\x5d-\x7e")  #87 (line in Coconut source)
_is_quoted_text = inClass("\x21\x23-\x5b\x5d-\x7e")  #88 (line in Coconut source)
_is_domain_text = inClass("\x21-\x5a\x5e-\x7e")  #89 (line in Coconut source)
_is_symbol = inClass("!#$%&'*+/=?^_`{|}~-")  #90 (line in Coconut source)


def _or_control(pred: _coconut.typing.Callable[[str], bool]) -> _coconut.typing.Callable[[str], bool]:  #93 (line in Coconut source)
    return lambda c: pred(c) or _is_control(c)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_control)  #93 (line in Coconut source)


_spaces = takeWhile1(inClass(" \t"))  #96 (line in Coconut source)
_line = (_coconut_op_U2a_U3e)(string(b"\r\n"), _spaces)  #97 (line in Coconut source)

#: folding white space, which may go on on another line
_fws: Parser[Unit] = (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(_spaces, _optional(_line))), skipMany1(_line))  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)

#: any character after a backslash
_quoted_pair: Parser[bytes] = ((_coconut_op_U2a_U3e)(char("\\"), satisfy(((lambda _coconut_obj: _coconut_obj.isascii()) if TYPE_CHECKING else _coconut.operator.methodcaller("isascii"))))).__fmap__(  #103 (line in Coconut source)
    lambda c: b"\\" + c.encode("latin-1"))  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)


@lazy  #108 (line in Coconut source)
@_coconut_tco  #109 (line in Coconut source)
@_coconut_lazy_annotated  #109 (line in Coconut source)
def _comment() -> Parser[Unit]:  #109 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))((_coconut_op_U2a_U3e)(char("("),  #110 (line in Coconut source)
        skipMany(  #111 (line in Coconut source)
            (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U24_U3e)(takeWhile1(_or_control(_is_comment_text)), ())), ((_coconut_op_U24_U3e)(  #112 (line in Coconut source)
            _quoted_pair, ()))),  #113 (line in Coconut source)
            _comment),  #114 (line in Coconut source)
            _fws))),  #115 (line in Coconut source)
        char(")"))  #117 (line in Coconut source)



_cfws: Parser[Unit] = skipMany((_coconut_op_U3c_U7c_U3e)(_comment, _fws))  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


# The parts of an address:


@_coconut_tco  #127 (line in Coconut source)
def _pieces(p: Parser[bytes]) -> Parser[bytes]:  #127 (line in Coconut source)
    """Any number of pieces, with white space that might be before each and after the last."""  #128 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut_op_U3c_U2a)(many_((_coconut_op_U2a_U3e)(_optional(_fws), p)), _optional(_fws))).__fmap__)(b"".join)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #127 (line in Coconut source)


_atom = takeWhile1(lambda c: _is_alpha_num(c) or _is_symbol(c))  #132 (line in Coconut source)

_quoted_string: Parser[bytes] = _between1(  #134 (line in Coconut source)
    char('"'), _pieces((_coconut_op_U3c_U7c_U3e)(takeWhile1(_or_control(_is_quoted_text)), _quoted_pair))  #135 (line in Coconut source)
    ).__fmap__(lambda text: b'"' + text + b'"')  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)

_local: Parser[bytes] = sepBy1(  #138 (line in Coconut source)
    _between1(_cfws, (_coconut_op_U3c_U7c_U3e)(_atom, _quoted_string)), char(".")  #139 (line in Coconut source)
    ).__fmap__(b".".join)  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)


@do  #143 (line in Coconut source)
@_coconut_lazy_annotated  #144 (line in Coconut source)
async def _domain_label() -> Parser[bytes]:  #144 (line in Coconut source)
    """A part of a domain between dots: RFC 1035 says how long it can be."""  #145 (line in Coconut source)
    label = await _between1(  #146 (line in Coconut source)
        _cfws, takeWhile1(lambda c: _is_alpha_num(c) or c == "-"))  #147 (line in Coconut source)
    if label.startswith(b"-"):  #149 (line in Coconut source)
        await _fail("a label can't start with a hyphen")  #150 (line in Coconut source)
    if len(label) > 63 or label.endswith(b"-"):  #151 (line in Coconut source)
        await _fail("a label is too long, or ends with a hyphen")  #152 (line in Coconut source)
    return pure(label)  #153 (line in Coconut source)



@do  #156 (line in Coconut source)
@_coconut_lazy_annotated  #157 (line in Coconut source)
async def _domain_name() -> Parser[bytes]:  #157 (line in Coconut source)
    name = b".".join(  #158 (line in Coconut source)
        await ((_coconut_op_U3c_U2a)(sepBy1(_domain_label(), char(".")), _optional(char(".")))))  #159 (line in Coconut source)
    if len(name) > 253:  #161 (line in Coconut source)
        await _fail("domain is too long")  #162 (line in Coconut source)
    return pure(name)  #163 (line in Coconut source)



_domain_literal: Parser[bytes] = ((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #166 (line in Coconut source)
    _cfws,  #167 (line in Coconut source)
    char("[")),  #168 (line in Coconut source)
    _pieces(takeWhile1(_or_control(_is_domain_text)))),  #169 (line in Coconut source)
    char("]")),  #170 (line in Coconut source)
    _cfws)  #171 (line in Coconut source)
    ).__fmap__(lambda text: b"[" + text + b"]")  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _fail(msg: str) -> Parser[T.Any]:  #175 (line in Coconut source)
    return _coconut_tail_call_of(Parser.__fail__)(msg)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #175 (line in Coconut source)


@lazy  #178 (line in Coconut source)
@do  #179 (line in Coconut source)
@_coconut_lazy_annotated  #180 (line in Coconut source)
async def addrSpec() -> Parser[EmailAddress]:  #180 (line in Coconut source)
    """
    addrSpec :: Parser EmailAddress
    -- RFC 3696 (with its erratum 1690) says how long an address can be
    """  #184 (line in Coconut source)
    local = await _local  #185 (line in Coconut source)
    if len(local) > 64:  #186 (line in Coconut source)
        await _fail("local-part of email is too long (more than 64 octets)")  #187 (line in Coconut source)
    await ((_coconut_op_U3c_U3f_U3e)(char("@"), "at sign"))  #188 (line in Coconut source)
    domain = await ((_coconut_op_U3c_U7c_U3e)(_domain_name(), _domain_literal))  #189 (line in Coconut source)
    if len(local) + len(domain) + 1 > 254:  #190 (line in Coconut source)
        await _fail("email address is too long (more than 254 octets)")  #191 (line in Coconut source)
    return pure(EmailAddress(local, domain))  #192 (line in Coconut source)



__all__ = [  #195 (line in Coconut source)
    "addrSpec",  #196 (line in Coconut source)
    "localPart",  #197 (line in Coconut source)
    "domainPart",  #198 (line in Coconut source)
    "EmailAddress",  #199 (line in Coconut source)
    "unsafeEmailAddress",  #200 (line in Coconut source)
    "toByteString"]  #201 (line in Coconut source)
