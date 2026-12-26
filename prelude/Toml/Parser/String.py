#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcfe1229a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Toml/Parser/String.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Parser.String (the tomland package): parsers of TOML's four kinds of
strings.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude import _coconut_op_U2a_U3e  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U24  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #8 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.Control.Monad.Fail import fail  #12 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #13 (line in Coconut source)
from prelude.Text.Megaparsec import anySingle  #13 (line in Coconut source)
from prelude.Text.Megaparsec import many  #13 (line in Coconut source)
from prelude.Text.Megaparsec import manyTill  #13 (line in Coconut source)
from prelude.Text.Megaparsec import optional  #13 (line in Coconut source)
from prelude.Text.Megaparsec import takeP  #13 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhile1P  #13 (line in Coconut source)
from prelude.Text.Megaparsec import try_  #13 (line in Coconut source)
from prelude.Text.Megaparsec import _coconut_op_U3c_U3f_U3e  #13 (line in Coconut source)
from prelude.Text.Megaparsec.Char import char  #16 (line in Coconut source)
from prelude.Text.Megaparsec.Char import eol  #16 (line in Coconut source)
from prelude.Text.Megaparsec.Char import hspace  #16 (line in Coconut source)
from prelude.Text.Megaparsec.Char import space  #16 (line in Coconut source)
from prelude.Text.Megaparsec.Char import string  #16 (line in Coconut source)
from prelude.Toml.Parser.Core import lexeme  #17 (line in Coconut source)


def _is_control(c: str) -> bool:  #20 (line in Coconut source)
    return c < " " and c != "\t" or c == "\x7f"  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_control)  #20 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def _plain(but: str) -> Parsec[str]:  #23 (line in Coconut source)
    """The characters up to a control character or one of these."""  #24 (line in Coconut source)
    return _coconut_tail_call_of(takeWhile1P)(Just("non-control char"), lambda c: not _is_control(c) and c not in but)  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #23 (line in Coconut source)


_escapes = {"b": "\b", "t": "\t", "n": "\n", "f": "\f", "r": "\r", '"': '"', "\\": "\\"}  #28 (line in Coconut source)


@do  #31 (line in Coconut source)
async def _escape() -> Parsec[str]:  #32 (line in Coconut source)
    c = await ((_coconut_op_U2a_U3e)(char("\\"), anySingle))  #33 (line in Coconut source)
    _coconut_case_match_to_0 = c  #34 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
    _coconut_case_match_check_0 = True  #35 (line in Coconut source)
    if _coconut_case_match_check_0:  #35 (line in Coconut source)
        _coconut_case_match_check_0 = False  #35 (line in Coconut source)
        if not _coconut_case_match_check_0:  #35 (line in Coconut source)
            if _coconut_case_match_to_0 == "u":  #35 (line in Coconut source)
                _coconut_case_match_check_0 = True  #35 (line in Coconut source)

        if not _coconut_case_match_check_0:  #35 (line in Coconut source)
            if _coconut_case_match_to_0 == "U":  #35 (line in Coconut source)
                _coconut_case_match_check_0 = True  #35 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #35 (line in Coconut source)
        if TYPE_CHECKING:  #35 (line in Coconut source)
            try: assert c is not None  #35 (line in Coconut source)
            finally: pass  #35 (line in Coconut source)
        digits = await takeP(Just("hexadecimal digits"), 4 if c == "u" else 8)  #36 (line in Coconut source)
        code = (  #37 (line in Coconut source)
            int(digits, 16)  #38 (line in Coconut source)
            if all((d in "0123456789abcdefABCDEF" for d in digits))  #39 (line in Coconut source)
            else -1)  #40 (line in Coconut source)
        valid = 0 <= code <= 0xD7FF or 0xE000 <= code <= 0x10FFFF  #42 (line in Coconut source)
        return (  #43 (line in Coconut source)
            pure(chr(code))  #44 (line in Coconut source)
            if valid  #45 (line in Coconut source)
            else fail(f"Invalid unicode character: \\{c}{digits}"))  #46 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #48 (line in Coconut source)
        if TYPE_CHECKING:  #48 (line in Coconut source)
            try: assert c not in ("u", "U")  #48 (line in Coconut source)
            finally: pass  #48 (line in Coconut source)
        return (  #49 (line in Coconut source)
            pure(_escapes[c])  #50 (line in Coconut source)
            if c in _escapes  #51 (line in Coconut source)
            else fail(f"Invalid escape sequence: \\{c}"))  #52 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escape)  #31 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _joined(p: Parsec[T.List[str]]) -> Parsec[str]:  #56 (line in Coconut source)
    return _coconut_tail_call_of(p.__fmap__)("".join)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #56 (line in Coconut source)


_basic: Parsec[str] = _joined((_coconut_op_U2a_U3e)(  #59 (line in Coconut source)
    char('"'), manyTill((_coconut_op_U3c_U7c_U3e)(_plain("\"\\"), _escape()), char('"'))))  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
_literal: Parsec[str] = _joined((_coconut_op_U2a_U3e)(char("'"), manyTill(_plain("'"), char("'"))))  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)

#: basicStringP :: Parser Text
basicStringP: Parsec[str] = lexeme(_basic)  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)

#: literalStringP :: Parser Text
literalStringP: Parsec[str] = lexeme(_literal)  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _multiline(quote: str, part: Parsec[str]) -> Parsec[str]:  #71 (line in Coconut source)
    """
    A string between three of a quote on each side, which can have one or two
    of them in it, even at the end.
    """  #75 (line in Coconut source)
    _coconut_where_parts_0 = manyTill((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(part, eol), string(quote)), try_(string(quote * 3)))  #79 (line in Coconut source)
    _coconut_where__with_last_quotes_0 = lambda xs: (bind)(many(char(quote)),  #80 (line in Coconut source)
        (lambda qs: pure(xs + qs) if len(qs) < 3 else fail("too many quotes")))  #81 (line in Coconut source)


    #: A backslash at the end of a line, which skips the white space after it.
    return _coconut_tail_call_of(lexeme)(  #76 (line in Coconut source)
        _joined((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(string(quote * 3), optional(eol)), ((bind)(_coconut_where_parts_0, _coconut_where__with_last_quotes_0)))))  #77 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_multiline)  #71 (line in Coconut source)


_line_ending: Parsec[str] = (_coconut_op_U3c_U24)("", ((_coconut_op_U2a_U3e)(try_((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(char("\\"), hspace), eol)), space)))  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)

#: multilineBasicStringP :: Parser Text
multilineBasicStringP: Parsec[str] = _multiline(  #89 (line in Coconut source)
    '"', (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(_plain("\"\\"), _line_ending), _escape()))  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #89 (line in Coconut source)
    _coconut.globals())  #90 (line in Coconut source)

#: multilineLiteralStringP :: Parser Text
multilineLiteralStringP: Parsec[str] = _multiline("'", _plain("'"))  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)

#: textP :: Parser Text
textP: Parsec[str] = (  #97 (line in Coconut source)
    (_coconut_op_U3c_U3f_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U3f_U3e)(multilineBasicStringP, "multiline basic string")), ((_coconut_op_U3c_U3f_U3e)(  #98 (line in Coconut source)
    multilineLiteralStringP, "multiline literal string"))), ((_coconut_op_U3c_U3f_U3e)(  #99 (line in Coconut source)
    literalStringP, "literal string"))), ((_coconut_op_U3c_U3f_U3e)(  #100 (line in Coconut source)
    basicStringP, "basic string"))),  #101 (line in Coconut source)
    "text"))  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)


__all__ = [  #106 (line in Coconut source)
    "basicStringP",  #107 (line in Coconut source)
    "literalStringP",  #108 (line in Coconut source)
    "multilineBasicStringP",  #109 (line in Coconut source)
    "multilineLiteralStringP",  #110 (line in Coconut source)
    "textP"]  #111 (line in Coconut source)
