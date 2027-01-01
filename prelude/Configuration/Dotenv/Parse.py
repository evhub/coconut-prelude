#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf8402527

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Configuration/Dotenv/Parse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Configuration.Dotenv.Parse (the dotenv package): the parser of .env files."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude.base.classes import empty  #5 (line in Coconut source)
from prelude.base.classes import pure  #5 (line in Coconut source)
from prelude.base.do_notation import do  #6 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import CommandInterpolation  #7 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import DoubleQuoted  #7 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import ParsedVariable  #7 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import SingleQuoted  #7 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import Unquoted  #7 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import VarFragment  #7 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import VarInterpolation  #7 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import VarLiteral  #7 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import VarValue  #7 (line in Coconut source)
from prelude.Text.Megaparsec import anySingle  #18 (line in Coconut source)
from prelude.Text.Megaparsec import between  #18 (line in Coconut source)
from prelude.Text.Megaparsec import choice  #18 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #18 (line in Coconut source)
from prelude.Text.Megaparsec import many  #18 (line in Coconut source)
from prelude.Text.Megaparsec import noneOf  #18 (line in Coconut source)
from prelude.Text.Megaparsec import oneOf  #18 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #18 (line in Coconut source)
from prelude.Text.Megaparsec import sepEndBy  #18 (line in Coconut source)
from prelude.Text.Megaparsec import some  #18 (line in Coconut source)
from prelude.Text.Megaparsec import _coconut_op_U3c_U3f_U3e  #18 (line in Coconut source)
from prelude.Text.Megaparsec.Char import char  #31 (line in Coconut source)
from prelude.Text.Megaparsec.Char import digitChar  #31 (line in Coconut source)
from prelude.Text.Megaparsec.Char import eol  #31 (line in Coconut source)
from prelude.Text.Megaparsec.Char import letterChar  #31 (line in Coconut source)
from prelude.Text.Megaparsec.Char import spaceChar  #31 (line in Coconut source)
import prelude.Text.Megaparsec.Char.Lexer as L  #32 (line in Coconut source)

_comment = L.skipLineComment("#")  #34 (line in Coconut source)
_spaces = L.space(oneOf(" \t"), _comment, empty)  #35 (line in Coconut source)
_lines = L.space(spaceChar, _comment, empty)  #36 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)

@_coconut_tco  #39 (line in Coconut source)
def _token(p: Parsec[_coconut_typevar_A_0]) -> Parsec[_coconut_typevar_A_0]:  #39 (line in Coconut source)
    return _coconut_tail_call_of(L.lexeme)(_spaces, p)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #39 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def _symbol(text: str) -> Parsec[str]:  #42 (line in Coconut source)
    return _coconut_tail_call_of(L.symbol)(_spaces, text)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbol)  #42 (line in Coconut source)


_first_char = char("_").__alt__(letterChar)  #45 (line in Coconut source)

_variable_name: Parsec[str] = (_coconut_op_U3c_U3f_U3e)(_first_char.__bind__(  #47 (line in Coconut source)
    lambda first: many(_first_char.__alt__(digitChar)).__fmap__(lambda rest: first + "".join(rest))),  #48 (line in Coconut source)
    "variable name")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)

_escaped = (_coconut_op_U3c_U3f_U3e)((char("\\").__bind__(const(anySingle))), "escaped character")  #51 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _literal(special: str) -> Parsec[VarFragment]:  #54 (line in Coconut source)
    return _coconut_tail_call_of(some(_escaped.__alt__((_coconut_op_U3c_U3f_U3e)(noneOf(special), "unescaped character"))).__fmap__)(_coconut_base_compose(  #55 (line in Coconut source)
        "".join, (VarLiteral, 0, False)))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal)  #54 (line in Coconut source)


_interpolated: Parsec[VarFragment] = (  #60 (line in Coconut source)
    between(_symbol("${"), _symbol("}"), _variable_name)  #61 (line in Coconut source)
    .__alt__(char("$").__bind__(const(_variable_name)))  #62 (line in Coconut source)
    .__fmap__(VarInterpolation))  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _quoted(quote: str) -> Parsec[str]:  #67 (line in Coconut source)
    return _coconut_tail_call_of(between(char(quote), char(quote), many(_escaped.__alt__(noneOf(quote + "\\")))).__fmap__)(  #68 (line in Coconut source)
        "".join)  #69 (line in Coconut source)


#: -- a word as shells have them, some of which can be in quotes
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #67 (line in Coconut source)


_word: Parsec[str] = some(  #74 (line in Coconut source)
    choice([_quoted('"'), _quoted("'"), _escaped, noneOf(" \t\r\n\"'\\()|&;<>`$")])  #75 (line in Coconut source)
    ).__fmap__("".join)  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _command(words: T.List[str]) -> VarFragment:  #79 (line in Coconut source)
    _coconut_case_match_to_0 = words  #79 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
    if TYPE_CHECKING:  #80 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #80 (line in Coconut source)
        _coconut_match_set_name_command = _coconut.unmatched  #80 (line in Coconut source)
        _coconut_match_set_name_arguments = _coconut.unmatched  #80 (line in Coconut source)
        command = _coconut.unmatched  #80 (line in Coconut source)
        arguments = _coconut.unmatched  #80 (line in Coconut source)
    if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)):  #80 (line in Coconut source)
        _coconut_match_temp_0 = _coconut.list(_coconut_case_match_to_0) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_0) is not _coconut.list else _coconut_case_match_to_0  #80 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_0) >= 1:  #80 (line in Coconut source)
            _coconut_match_set_name_command = _coconut_match_temp_0[0]  #80 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[1:]  #80 (line in Coconut source)
            _coconut_match_set_name_arguments = _coconut_match_temp_1  #80 (line in Coconut source)
            _coconut_case_match_check_0 = True  #80 (line in Coconut source)
    if _coconut_case_match_check_0:  #80 (line in Coconut source)
        command = _coconut_match_set_name_command  #80 (line in Coconut source)
        arguments = _coconut_match_set_name_arguments  #80 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types))):  #80 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [command, *arguments]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
        return _coconut_tail_call_of(CommandInterpolation)(command, arguments)  #80 (line in Coconut source)
    return _coconut_tail_call_of(VarLiteral)("")  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command)  #79 (line in Coconut source)


_interpolated_command: Parsec[VarFragment] = between(  #84 (line in Coconut source)
    _symbol("$("),  #85 (line in Coconut source)
    _symbol(")"),  #86 (line in Coconut source)
    many(spaceChar).__bind__(const(sepEndBy(_word, some(spaceChar))))  #87 (line in Coconut source)
    ).__fmap__(_command)  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _fragments(special: str) -> Parsec[T.List[VarFragment]]:  #91 (line in Coconut source)
    return _coconut_tail_call_of(many)(choice([_interpolated_command, _interpolated, _literal("$\\" + special)]))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fragments)  #91 (line in Coconut source)


_value: Parsec[VarValue] = (_coconut_op_U3c_U3f_U3e)(choice([  #95 (line in Coconut source)
    between(char("'"), char("'"), many(_literal("'\\"))).__fmap__(SingleQuoted),  #96 (line in Coconut source)
    between(char('"'), char('"'), _fragments('"')).__fmap__(DoubleQuoted),  #97 (line in Coconut source)
    _fragments("'\" \t\n\r").__fmap__(Unquoted)]),  #98 (line in Coconut source)
    "variable value")  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)


@do  #102 (line in Coconut source)
@_coconut_lazy_annotated  #103 (line in Coconut source)
async def _line() -> Parsec[ParsedVariable]:  #103 (line in Coconut source)
    name = await _token(_variable_name)  #104 (line in Coconut source)
    await _token(char("="))  #105 (line in Coconut source)
    value = await _token(_value)  #106 (line in Coconut source)
    return pure(ParsedVariable(name, value))  #107 (line in Coconut source)


#: configParser :: Parser [ParsedVariable] -- for Text.Megaparsec

configParser: Parsec[T.List[ParsedVariable]] = between(  #111 (line in Coconut source)
    _lines, eof, sepEndBy(_line(), eol.__bind__(const(_lines))))  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


__all__ = ["configParser",]  #116 (line in Coconut source)
