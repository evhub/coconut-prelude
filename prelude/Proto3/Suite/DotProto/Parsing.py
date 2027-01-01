#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8bf9207d

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Proto3/Suite/DotProto/Parsing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Proto3.Suite.DotProto.Parsing (the proto3-suite package): reading .proto files.
Comments are left out, as they are in Haskell.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



from pathlib import Path as _Path  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Aggregate  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Anonymous  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Bool  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import BoolLit  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Bytes  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProto  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoDefinition  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnum  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnumField  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnumOption  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnumPart  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnumReserved  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoField  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoIdentifier  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoImport  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessage  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageDefinition  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageField  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageOneOf  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageOption  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessagePart  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageReserved  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoOption  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoPrimType  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoReservedField  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoService  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoServiceOption  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoServicePart  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoServiceRPCMethod  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoType  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoValue  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Double  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import FieldRange  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Fixed32  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Fixed64  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Float  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import FloatLit  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Identifier  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Int32  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Int64  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import IntLit  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Map  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Named  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Optional  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Prim  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Qualified  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import RPCMethod  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Repeated  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import ReservedIdentifier  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import SFixed32  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import SFixed64  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import SInt32  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import SInt64  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Single  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import SingleField  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import String  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import StringLit  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import UInt32  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import UInt64  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import identifier  #14 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import identifierText  #14 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #77 (line in Coconut source)
from prelude.Text.Megaparsec import between  #77 (line in Coconut source)
from prelude.Text.Megaparsec import choice  #77 (line in Coconut source)
from prelude.Text.Megaparsec import count_  #77 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #77 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #77 (line in Coconut source)
from prelude.Text.Megaparsec import many  #77 (line in Coconut source)
from prelude.Text.Megaparsec import notFollowedBy  #77 (line in Coconut source)
from prelude.Text.Megaparsec import match_  #77 (line in Coconut source)
from prelude.Text.Megaparsec import option  #77 (line in Coconut source)
from prelude.Text.Megaparsec import parse  #77 (line in Coconut source)
from prelude.Text.Megaparsec import satisfy  #77 (line in Coconut source)
from prelude.Text.Megaparsec import sepBy1  #77 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhile1P  #77 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhileP  #77 (line in Coconut source)
from prelude.Text.Megaparsec import try_  #77 (line in Coconut source)
from prelude.Text.Megaparsec import _coconut_op_U3c_U3f_U3e  #77 (line in Coconut source)
from prelude.Text.Megaparsec.Char import char  #96 (line in Coconut source)
from prelude.Text.Megaparsec.Char import string  #96 (line in Coconut source)
import prelude.Text.Megaparsec.Char.Lexer as Lexer  #97 (line in Coconut source)
from prelude.Text.Megaparsec.Error import ParseErrorBundle  #98 (line in Coconut source)


_spaces: Parsec[Unit] = Lexer.space(  #101 (line in Coconut source)
    takeWhile1P(Just("white space"), ((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace"))).__fmap__(const(())),  #102 (line in Coconut source)
    Lexer.skipLineComment("//"),  #103 (line in Coconut source)
    Lexer.skipBlockComment("/*", "*/"))  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def _token(p: Parsec[_coconut_typevar_A_0]) -> Parsec[_coconut_typevar_A_0]:  #108 (line in Coconut source)
    return _coconut_tail_call_of(Lexer.lexeme)(_spaces, p)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #108 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _symbol(s: str) -> Parsec[str]:  #111 (line in Coconut source)
    return _coconut_tail_call_of(Lexer.symbol)(_spaces, s)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbol)  #111 (line in Coconut source)


_WORD = lambda c: c.isalnum() or c == "_"  #114 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _keyword(word: str) -> Parsec[str]:  #117 (line in Coconut source)
    """A word, and not only the start of a longer one."""  #118 (line in Coconut source)
    return _coconut_tail_call_of(_token)(try_((_coconut_op_U3c_U2a)(string(word), notFollowedBy(satisfy(_WORD)))))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keyword)  #117 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def _braces(p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #122 (line in Coconut source)
    return _coconut_tail_call_of(between)(_symbol("{"), _symbol("}"), p)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_braces)  #122 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def _comma_sep(p: Parsec[_coconut_typevar_A_2]) -> Parsec[T.List[_coconut_typevar_A_2]]:  #125 (line in Coconut source)
    return _coconut_tail_call_of(sepBy1)(p, _symbol(","))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comma_sep)  #125 (line in Coconut source)


_semi: Parsec[str] = _symbol(";")  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)


# Names:


_identifier_name: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(satisfy(lambda c: c.isalpha() or c == "_").__bind__(  #134 (line in Coconut source)
    lambda first: takeWhileP(Just("letter"), _WORD).__fmap__((_coconut_left_section(_coconut.operator.add, first)))),  #135 (line in Coconut source)
    "identifier")  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)

_single: Parsec[DotProtoIdentifier] = _token(_identifier_name).__fmap__(Single)  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)
_dotted: Parsec[DotProtoIdentifier] = sepBy1(_identifier_name, char(".")).__fmap__(  #139 (line in Coconut source)
    lambda names: identifier(".".join(names)))  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)
_identifier: Parsec[DotProtoIdentifier] = _token(_dotted)  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)
# (a name that starts with a dot is the whole name, which is kept with its dot)
_type_name: Parsec[DotProtoIdentifier] = _token(  #144 (line in Coconut source)
    (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(char("."), _dotted)).__fmap__(lambda name: identifier("." + identifierText(name))),  #145 (line in Coconut source)
    _dotted))  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)


# Values:


_ESCAPES: T.Dict[str, str] = {  #153 (line in Coconut source)
    "a": "\a", "b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t", "v": "\v",  #154 (line in Coconut source)
    "\\": "\\", "'": "'", '"': '"', "?": "?"}  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _escaped(base: int, first: str, most: int) -> Parsec[str]:  #159 (line in Coconut source)
    """A character by its number."""  #160 (line in Coconut source)
    return _coconut_tail_call_of(count_(1, most, satisfy(lambda c: c in "0123456789abcdefABCDEF"[:base if base == 8 else None])).__fmap__)(  #161 (line in Coconut source)
        lambda digits: chr(int(first + "".join(digits), base)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _string_in(quote: str) -> Parsec[str]:  #166 (line in Coconut source)
    return _coconut_tail_call_of(between(char(quote), char(quote), many((_coconut_op_U3c_U7c_U3e)(  #167 (line in Coconut source)
        takeWhile1P(Just("character"), lambda c: c not in "\0\n\\" + quote), ((_coconut_op_U2a_U3e)(  #168 (line in Coconut source)
        char("\\"), ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U2a_U3e)(((_coconut_op_U3c_U7c_U3e)(  #169 (line in Coconut source)
            char("x"), char("X"))), _escaped(16, "", 2)),  #170 (line in Coconut source)
            _escaped(8, "", 3)),  #171 (line in Coconut source)
            satisfy(lambda c: c in _ESCAPES).__fmap__(lambda c: _ESCAPES[c]))))))  #172 (line in Coconut source)
        )).__fmap__)("".join)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string_in)  #166 (line in Coconut source)


_plain_string: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(_token((_coconut_op_U3c_U7c_U3e)(_string_in('"'), _string_in("'"))), "string")  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)

# (a string can be in pieces)
_string: Parsec[str] = _plain_string.__bind__(  #180 (line in Coconut source)
    lambda first: many(_plain_string).__fmap__(lambda rest: "".join([first, *rest])))  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)

_integer: Parsec[int] = (_coconut_op_U3c_U3f_U3e)(_token((_coconut_op_U3c_U2a)(Lexer.signed(_spaces, ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U2a_U3e)(  #184 (line in Coconut source)
    try_((_coconut_op_U2a_U3e)(char("0"), ((_coconut_op_U3c_U7c_U3e)(char("x"), char("X"))))), Lexer.hexadecimal),  #185 (line in Coconut source)
    try_((_coconut_op_U2a_U3e)(  #186 (line in Coconut source)
        char("0"), takeWhile1P(Just("octal digit"), lambda c: c in "01234567"))  #187 (line in Coconut source)
    ).__fmap__(_coconut_complex_partial(int, {1: 8}, 2, ()))),  #188 (line in Coconut source)
    Lexer.decimal))),  #189 (line in Coconut source)
    notFollowedBy(satisfy(_WORD)))), "integer")  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)

_float: Parsec[float] = _token((_coconut_op_U3c_U2a)(  #192 (line in Coconut source)
    Lexer.signed(_spaces, Lexer.float), notFollowedBy(satisfy(_WORD))))  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def _inside_braces() -> Parsec[str]:  #197 (line in Coconut source)
    """What's between braces, as it is, with the braces and strings that are in it."""  #198 (line in Coconut source)
    return _coconut_tail_call_of(many((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #199 (line in Coconut source)
        takeWhile1P(Just("character"), lambda c: c not in "{}\"'"),  #200 (line in Coconut source)
        match_((_coconut_op_U3c_U7c_U3e)(_string_in('"'), _string_in("'"))).__fmap__(_coconut.operator.itemgetter((0)))),  #201 (line in Coconut source)
        between(char("{"), char("}"), lazy(_inside_braces)).__fmap__(lambda s: f"{{{s}}}"))  #202 (line in Coconut source)
        ).__fmap__)("".join)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside_braces)  #197 (line in Coconut source)


_value: Parsec[DotProtoValue] = (_coconut_op_U3c_U3f_U3e)(choice([  #206 (line in Coconut source)
    _keyword("true").__fmap__(const(BoolLit(True))),  #207 (line in Coconut source)
    _keyword("false").__fmap__(const(BoolLit(False))),  #208 (line in Coconut source)
    _string.__fmap__(StringLit),  #209 (line in Coconut source)
    try_(_float).__fmap__(FloatLit),  #210 (line in Coconut source)
    _integer.__fmap__(IntLit),  #211 (line in Coconut source)
    _token(between(char("{"), char("}"), _inside_braces())).__fmap__(Aggregate),  #212 (line in Coconut source)
    _identifier.__fmap__(Identifier)]),  #213 (line in Coconut source)
    "value")  #214 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #206 (line in Coconut source)


# Options:


_in_parens: Parsec[DotProtoIdentifier] = between(_symbol("("), char(")"), _type_name)  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #220 (line in Coconut source)

#: pOptionId :: ProtoParser DotProtoIdentifier
#: -- name, name.of.it, (a.custom.one), or (a.custom.one).name
pOptionId: Parsec[DotProtoIdentifier] = _token((_coconut_op_U3c_U7c_U3e)(  #224 (line in Coconut source)
    _in_parens.__bind__(  #225 (line in Coconut source)
        lambda name: (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(char("."), _dotted)).__fmap__(_coconut_partial(Qualified, name)), pure(  #226 (line in Coconut source)
            Qualified(name, Anonymous())))),  #227 (line in Coconut source)
    _dotted))  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #224 (line in Coconut source)

_assignment: Parsec[DotProtoOption] = pOptionId.__bind__(  #233 (line in Coconut source)
    lambda name: ((_coconut_op_U2a_U3e)(_symbol("="), _value)).__fmap__(_coconut_partial(DotProtoOption, name)))  #234 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #233 (line in Coconut source)
_option: Parsec[DotProtoOption] = (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(_keyword("option"), _assignment), _semi)  #236 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #236 (line in Coconut source)
_field_options: Parsec[T.List[DotProtoOption]] = option(  #237 (line in Coconut source)
    [], between(_symbol("["), _symbol("]"), _comma_sep(_assignment)))  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #237 (line in Coconut source)


# What messages, enums, and services have in them:


_PRIMITIVES: T.Dict[str, DotProtoPrimType] = {  #245 (line in Coconut source)
    type(tp).__name__.lower(): tp for tp in (  #246 (line in Coconut source)
        Int32(), Int64(), SInt32(), SInt64(), UInt32(), UInt64(), Fixed32(), Fixed64(),  #247 (line in Coconut source)
        SFixed32(), SFixed64(), String(), Bytes(), Bool(), Float(), Double())}  #248 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)

_prim_type: Parsec[DotProtoPrimType] = (_coconut_op_U3c_U3f_U3e)(_type_name.__fmap__(  #252 (line in Coconut source)
    lambda name: ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := _PRIMITIVES.get(identifierText(name))) else Named(name) if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else Named(name) if (__coconut_none_coalesce_0__ := _PRIMITIVES.get(identifierText(name))) is None else __coconut_none_coalesce_0__)),  #253 (line in Coconut source)
    "type")  #254 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #252 (line in Coconut source)


@do  #257 (line in Coconut source)
@_coconut_lazy_annotated  #258 (line in Coconut source)
async def _map_type() -> Parsec[DotProtoType]:  #258 (line in Coconut source)
    await try_((_coconut_op_U3c_U2a)(_keyword("map"), _symbol("<")))  #259 (line in Coconut source)
    key = await _prim_type  #260 (line in Coconut source)
    await _symbol(",")  #261 (line in Coconut source)
    value = await _prim_type  #262 (line in Coconut source)
    await _symbol(">")  #263 (line in Coconut source)
    return pure(Map(key, value))  #264 (line in Coconut source)



_field_type: Parsec[DotProtoType] = ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #267 (line in Coconut source)
    _map_type(), ((_coconut_op_U2a_U3e)(  #268 (line in Coconut source)
    _keyword("optional"), _prim_type.__fmap__(Optional)))), ((_coconut_op_U2a_U3e)(  #269 (line in Coconut source)
    _keyword("repeated"), _prim_type.__fmap__(Repeated)))),  #270 (line in Coconut source)
    _prim_type.__fmap__(Prim)))  #271 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #267 (line in Coconut source)


@do  #275 (line in Coconut source)
@_coconut_lazy_annotated  #276 (line in Coconut source)
async def _field(tp_parser: Parsec[DotProtoType]) -> Parsec[DotProtoField]:  #276 (line in Coconut source)
    tp = await tp_parser  #277 (line in Coconut source)
    name = await _single  #278 (line in Coconut source)
    await _symbol("=")  #279 (line in Coconut source)
    number = await _integer  #280 (line in Coconut source)
    options = await _field_options  #281 (line in Coconut source)
    await _semi  #282 (line in Coconut source)
    return pure(DotProtoField(number, tp, name, tuple(options)))  #283 (line in Coconut source)



@_coconut_tco  #286 (line in Coconut source)
def _reserved(largest: int) -> Parsec[T.Tuple[DotProtoReservedField, ...]]:  #286 (line in Coconut source)
    _coconut_where_end_0 = (_coconut_op_U3c_U7c_U3e)(_integer, _keyword("max").__fmap__(const(largest)))  #291 (line in Coconut source)
    _coconut_where__range_0 = lambda n: ((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(  #292 (line in Coconut source)
        _keyword("to"), _coconut_where_end_0)).__fmap__(_coconut_partial(FieldRange, n)), pure(SingleField(n))))  #293 (line in Coconut source)


    return _coconut_tail_call_of((_coconut_op_U3c_U2a))((_coconut_op_U2a_U3e)(_keyword("reserved"), ((_coconut_op_U3c_U7c_U3e)(  #287 (line in Coconut source)
        _comma_sep(_integer.__bind__(_coconut_where__range_0)),  #288 (line in Coconut source)
        _comma_sep(_string.__fmap__(ReservedIdentifier)))).  #289 (line in Coconut source)
        __fmap__(tuple)), _semi)  #290 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reserved)  #286 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #298 (line in Coconut source)
def _parts(part: Parsec[_coconut_typevar_A_3]) -> Parsec[T.Tuple[_coconut_typevar_A_3, ...]]:  #297 (line in Coconut source)
    """Everything between braces, without the semicolons that are on their own."""  #298 (line in Coconut source)
    return _coconut_tail_call_of(_braces((_coconut_op_U2a_U3e)(many(_semi), many((_coconut_op_U3c_U2a)(part, many(_semi))))).__fmap__)(tuple)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #297 (line in Coconut source)


@do  #307 (line in Coconut source)
@_coconut_lazy_annotated  #308 (line in Coconut source)
async def _coconut_where__enum_field_0() -> Parsec[DotProtoEnumPart]:  #308 (line in Coconut source)
    name = await _single  #309 (line in Coconut source)
    await _symbol("=")  #310 (line in Coconut source)
    value = await _integer  #311 (line in Coconut source)
    options = await _field_options  #312 (line in Coconut source)
    await _semi  #313 (line in Coconut source)
    return pure(DotProtoEnumField(name, value, tuple(options)))  #314 (line in Coconut source)



_enum_part: Parsec[DotProtoEnumPart] = ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #302 (line in Coconut source)
    _reserved(2**31 - 1).__fmap__(DotProtoEnumReserved),  #303 (line in Coconut source)
    _option.__fmap__(DotProtoEnumOption)), _coconut_where__enum_field_0()))  #304 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #302 (line in Coconut source)

@do  #317 (line in Coconut source)
@_coconut_lazy_annotated  #318 (line in Coconut source)
async def _one_of() -> Parsec[DotProtoMessagePart]:  #318 (line in Coconut source)
    await _keyword("oneof")  #319 (line in Coconut source)
    name = await _single  #320 (line in Coconut source)
    parts = await _parts((_coconut_op_U3c_U7c_U3e)(  #321 (line in Coconut source)
        _option.__fmap__(const(None)), _field(_prim_type.__fmap__(Prim))))  #322 (line in Coconut source)
    return pure(DotProtoMessageOneOf(name, tuple((x for x in parts if x is not None))))  #324 (line in Coconut source)



_message_part: Parsec[DotProtoMessagePart] = ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #327 (line in Coconut source)
    _reserved(2**29 - 1).__fmap__(DotProtoMessageReserved),  #328 (line in Coconut source)
    _option.__fmap__(DotProtoMessageOption)),  #329 (line in Coconut source)
    _one_of()),  #330 (line in Coconut source)
    lazy(lambda: _message).__fmap__(DotProtoMessageDefinition)),  #331 (line in Coconut source)
    lazy(lambda: _enum).__fmap__(DotProtoMessageDefinition)),  #332 (line in Coconut source)
    _field(_field_type).__fmap__(DotProtoMessageField)))  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #327 (line in Coconut source)


@do  #337 (line in Coconut source)
@_coconut_lazy_annotated  #338 (line in Coconut source)
async def _method() -> Parsec[DotProtoServicePart]:  #338 (line in Coconut source)
    await _keyword("rpc")  #339 (line in Coconut source)
    name = await _single  #340 (line in Coconut source)
    request_streaming, request = await _message_type  #341 (line in Coconut source)
    await _keyword("returns")  #342 (line in Coconut source)
    response_streaming, response = await _message_type  #343 (line in Coconut source)
    options = await ((_coconut_op_U3c_U7c_U3e)(_parts(_option), _semi.__fmap__(const(()))))  #344 (line in Coconut source)
    return pure(DotProtoServiceRPCMethod(RPCMethod(  #345 (line in Coconut source)
        name, request, request_streaming, response, response_streaming, options)))  #346 (line in Coconut source)



_message_type: Parsec[(_coconut.typing.Tuple[bool, DotProtoIdentifier])] = between(  #350 (line in Coconut source)
    _symbol("("),  #351 (line in Coconut source)
    _symbol(")"),  #352 (line in Coconut source)
    (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(_keyword("stream"), _type_name)).__fmap__(_coconut_partial((_coconut_comma_op), True)),  #353 (line in Coconut source)
    _type_name.__fmap__(_coconut_partial((_coconut_comma_op), False))))  #354 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #350 (line in Coconut source)

_service_part: Parsec[DotProtoServicePart] = ((_coconut_op_U3c_U7c_U3e)(  #357 (line in Coconut source)
    _option.__fmap__(DotProtoServiceOption), _method()))  #358 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #357 (line in Coconut source)
    _coconut.globals())  #358 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def _definition(  #362 (line in Coconut source)
    word: str,  #363 (line in Coconut source)
    part: Parsec[T.Any],  #364 (line in Coconut source)
    make: _coconut.typing.Callable[[str, DotProtoIdentifier, T.Any], DotProtoDefinition]  #365 (line in Coconut source)
    ) -> Parsec[DotProtoDefinition]:  #366 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut_op_U2a_U3e)(_keyword(word), _single)).__bind__)(lambda name: _parts(part).__fmap__(_coconut_partial(make, "", name)))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_definition)  #362 (line in Coconut source)


_message: Parsec[DotProtoDefinition] = _definition(  #370 (line in Coconut source)
    "message", _message_part, DotProtoMessage)  #371 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #370 (line in Coconut source)
_enum: Parsec[DotProtoDefinition] = _definition("enum", _enum_part, DotProtoEnum)  #373 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #373 (line in Coconut source)
_service: Parsec[DotProtoDefinition] = _definition(  #374 (line in Coconut source)
    "service", _service_part, DotProtoService)  #375 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #374 (line in Coconut source)


# Files:


_syntax: Parsec[T.Any] = ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #382 (line in Coconut source)
    _keyword("syntax"),  #383 (line in Coconut source)
    _symbol("=")), ((_coconut_op_U3c_U7c_U3e)(  #384 (line in Coconut source)
    _symbol("'proto3'"), _symbol('"proto3"')))),  #385 (line in Coconut source)
    _semi))  #386 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #382 (line in Coconut source)

_import: Parsec[DotProtoImport] = (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(_keyword("import"), option(  #389 (line in Coconut source)
    "", (_coconut_op_U3c_U7c_U3e)(_keyword("weak"), _keyword("public"))  #390 (line in Coconut source)
    ).__bind__(  #391 (line in Coconut source)
    lambda kind: _string.__fmap__(_coconut_partial(DotProtoImport, T.cast(T.Any, kind))))),  #392 (line in Coconut source)
    _semi)  #393 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #389 (line in Coconut source)

_package: Parsec[DotProtoIdentifier] = (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(_keyword("package"), _identifier), _semi)  #395 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #395 (line in Coconut source)

# (new options for options, which are read over)
_extend: Parsec[None] = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(_keyword("extend"), _type_name), _parts(_message_part).__fmap__(  #398 (line in Coconut source)
    const(None)))  #399 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #398 (line in Coconut source)

_statement: Parsec[T.Any] = ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #402 (line in Coconut source)
    _import,  #403 (line in Coconut source)
    _package),  #404 (line in Coconut source)
    _option),  #405 (line in Coconut source)
    _extend),  #406 (line in Coconut source)
    _message),  #407 (line in Coconut source)
    _enum),  #408 (line in Coconut source)
    _service))  #409 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #402 (line in Coconut source)


#: topLevel :: Path -> ProtoParser DotProto
@_coconut_tco  #414 (line in Coconut source)
def _coconut_where__sorted_0(statements: _coconut.typing.Sequence[T.Any]) -> DotProto:  #417 (line in Coconut source)
    _coconut_where_packages_0 = [x for x in statements if (isinstance)(x, DotProtoIdentifier)]  #424 (line in Coconut source)


    return _coconut_tail_call_of(DotProto)(  #418 (line in Coconut source)
        tuple((x for x in statements if (isinstance)(x, DotProtoImport))),  #419 (line in Coconut source)
        tuple((x for x in statements if (isinstance)(x, DotProtoOption))),  #420 (line in Coconut source)
        _coconut_where_packages_0[0] if _coconut_where_packages_0 else None,  #421 (line in Coconut source)
        tuple((x for x in statements if (isinstance)(x, DotProtoDefinition))))  #422 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__sorted_0)  #417 (line in Coconut source)


topLevel: Parsec[DotProto] = ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #414 (line in Coconut source)
    _spaces, _syntax), many(_semi)), many((_coconut_op_U3c_U2a)(_statement, many(_semi)))), eof)  #415 (line in Coconut source)
    ).__fmap__(_coconut_where__sorted_0)  #416 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #414 (line in Coconut source)

@_coconut_tco  #427 (line in Coconut source)
def parseProto(s: str) -> Either[ParseErrorBundle, DotProto]:  #427 (line in Coconut source)
    """
    parseProto :: Path -> String -> Either ParseError DotProto
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(parseProtoWithFile)("", s)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseProto)  #427 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def parseProtoWithFile(path: str, s: str) -> Either[ParseErrorBundle, DotProto]:  #434 (line in Coconut source)
    """
    parseProtoWithFile :: Path -> String -> String -> Either ParseError DotProto
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of(parse)(topLevel, path, s)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseProtoWithFile)  #434 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def parseProtoFile(path: str) -> IO[Either[ParseErrorBundle, DotProto]]:  #441 (line in Coconut source)
    """
    parseProtoFile :: MonadIO m => Path -> FilePath -> m (Either ParseError DotProto)
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: _Path(path).read_text(encoding="utf-8")).__fmap__)(_coconut_partial(parseProtoWithFile, path))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseProtoFile)  #441 (line in Coconut source)


__all__ = [  #448 (line in Coconut source)
    "pOptionId",  #449 (line in Coconut source)
    "topLevel",  #450 (line in Coconut source)
    "parseProto",  #451 (line in Coconut source)
    "parseProtoWithFile",  #452 (line in Coconut source)
    "parseProtoFile"]  #453 (line in Coconut source)
