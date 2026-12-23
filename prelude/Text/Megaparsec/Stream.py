#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xab99e3e6

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Text/Megaparsec/Stream.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Megaparsec.Stream: the inputs that can be parsed, which are strs,
bytes (whose tokens are ints), and sequences of tokens of any other type,
such as the list that a separate lexer makes.

Tokens are shown in error messages with str. If they define __sourcePos__
(giving the SourcePos where the token started), errors say where in the
original text they were:

    data Token(kind, value, pos):
        def __str__(self) = self.value
        def __sourcePos__(self) = self.pos

Without it, the position of a token is its index in the sequence.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

from prelude.base.instances import defines  #19 (line in Coconut source)
from prelude.base.instances import method  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import SourcePos  #21 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import pos1  #21 (line in Coconut source)
from prelude.Text.Megaparsec.State import PosState  #22 (line in Coconut source)
from prelude.Text.Megaparsec.Unicode import charLength  #23 (line in Coconut source)
from prelude.Text.Megaparsec.Unicode import stringLength  #23 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def take1_(inp: T.Any) -> Maybe[T.Any]:  #26 (line in Coconut source)
    """
    take1_ :: Stream s => s -> Maybe (Token s, s)
    """  #29 (line in Coconut source)
    if len(inp):  #30 (line in Coconut source)
        return _coconut_tail_call_of(Just)((inp[0], inp[1:]))  #30 (line in Coconut source)
    return nothing  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take1_)  #26 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def takeN_(n: int, inp: T.Any) -> Maybe[T.Any]:  #33 (line in Coconut source)
    """
    takeN_ :: Stream s => Int -> s -> Maybe (Tokens s, s)
    -- the first n tokens (fewer if there aren't that many), and the rest;
    --  Nothing if n is positive but there aren't any
    """  #38 (line in Coconut source)
    if n > 0 and not len(inp):  #39 (line in Coconut source)
        return nothing  #39 (line in Coconut source)
    return _coconut_tail_call_of(Just)((inp[:max(n, 0)], inp[max(n, 0):]))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeN_)  #33 (line in Coconut source)


def takeWhile_(pred: _coconut.typing.Callable[[T.Any], bool], inp: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #42 (line in Coconut source)
    """
    takeWhile_ :: Stream s => (Token s -> Bool) -> s -> (Tokens s, s)
    """  #45 (line in Coconut source)
    _coconut_where_end_0 = _span(pred, inp, 0)  #47 (line in Coconut source)


    return (inp[:_coconut_where_end_0], inp[_coconut_where_end_0:])  #46 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile_)  #42 (line in Coconut source)


def _span(pred: _coconut.typing.Callable[[T.Any], bool], inp: T.Any, start: int) -> int:  #50 (line in Coconut source)
    """The index of the first token from start on that doesn't satisfy pred."""  #51 (line in Coconut source)
    return next((i for i in range(start, len(inp)) if not pred(inp[i])), len(inp))  #52 (line in Coconut source)


# Showing tokens:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span)  #50 (line in Coconut source)


if TYPE_CHECKING:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    def showTokens(toks: T.Any) -> str:  #58 (line in Coconut source)
        """
    showTokens :: VisualStream s => NonEmpty (Token s) -> String
    -- how error messages show some tokens: 'a', "abc", newline, ...
    """  #58 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    @_coconut_match_params('0 toks', {"toks": 'T.Any', "return": 'str'})  #62 (line in Coconut source)
    def showTokens(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
        """
    showTokens :: VisualStream s => NonEmpty (Token s) -> String
    -- how error messages show some tokens: 'a', "abc", newline, ...
    """  #58 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #58 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #58 (line in Coconut source)
        while True:  #58 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #58 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #58 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #58 (line in Coconut source)
            if not _coconut_match_check_0:  #64 (line in Coconut source)
                if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                    if _coconut_match_args[0] == "\r\n":  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)

                    return "crlf newline"  #64 (line in Coconut source)

            if not _coconut_match_check_0:  #65 (line in Coconut source)
                if TYPE_CHECKING:  #65 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                    if _coconut_match_args[0] == " ":  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
                if _coconut_match_check_0:  #65 (line in Coconut source)

                    return "space"  #65 (line in Coconut source)

            if not _coconut_match_check_0:  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                    _coconut_match_set_name_toks = _coconut_sentinel  #66 (line in Coconut source)
                    toks = _coconut_sentinel  #66 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("toks" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("toks")  #66 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, str):  #66 (line in Coconut source)
                        _coconut_match_set_name_toks = _coconut_match_temp_0  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)
                    toks = _coconut_match_set_name_toks  #66 (line in Coconut source)

                    if len(toks) == 1:  #67 (line in Coconut source)
                        return _coconut_tail_call_of(_char_names.get)(toks, f"'{toks}'")  #67 (line in Coconut source)
                    return '"' + "".join((f"<{_char_names[c]}>" if c in _char_names else c for c in toks)) + '"'  #68 (line in Coconut source)

            if not _coconut_match_check_0:  #70 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
                if TYPE_CHECKING:  #70 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #70 (line in Coconut source)
                    _coconut_match_set_name_toks = _coconut_sentinel  #70 (line in Coconut source)
                    toks = _coconut_sentinel  #70 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("toks" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("toks")  #70 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, bytes):  #70 (line in Coconut source)
                        _coconut_match_set_name_toks = _coconut_match_temp_1  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)
                    toks = _coconut_match_set_name_toks  #70 (line in Coconut source)

                    try:  #70 (line in Coconut source)
                        _coconut_tre_check_0 = showTokens is _coconut_recursive_func_0  #70 (line in Coconut source)
                    except _coconut.NameError:  #70 (line in Coconut source)
                        _coconut_tre_check_0 = False  #70 (line in Coconut source)
                    if _coconut_tre_check_0:  #70 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(toks.decode("latin-1"))  #70 (line in Coconut source)
                        continue  #70 (line in Coconut source)
                    else:  #70 (line in Coconut source)
                        return _coconut_tail_call_of(showTokens)(toks.decode("latin-1"))  #70 (line in Coconut source)


            if not _coconut_match_check_0:  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #71 (line in Coconut source)
                if TYPE_CHECKING:  #71 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #71 (line in Coconut source)
                    _coconut_match_set_name_toks = _coconut_sentinel  #71 (line in Coconut source)
                    toks = _coconut_sentinel  #71 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("toks" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("toks")  #71 (line in Coconut source)
                    _coconut_match_set_name_toks = _coconut_match_temp_2  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_0 = True  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)
                    toks = _coconut_match_set_name_toks  #71 (line in Coconut source)

                    return " ".join(map(str, toks))  #71 (line in Coconut source)



            if _coconut_match_check_0 is False:  #58 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def showTokens:', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
            return None  #58 (line in Coconut source)

    _coconut_recursive_func_0 = showTokens  #58 (line in Coconut source)



_char_names: T.Dict[str, str] = {  #74 (line in Coconut source)
    "\0": "null",  #75 (line in Coconut source)
    "\x01": "start of heading",  #76 (line in Coconut source)
    "\x02": "start of text",  #77 (line in Coconut source)
    "\x03": "end of text",  #78 (line in Coconut source)
    "\x04": "end of transmission",  #79 (line in Coconut source)
    "\x05": "enquiry",  #80 (line in Coconut source)
    "\x06": "acknowledge",  #81 (line in Coconut source)
    "\a": "bell",  #82 (line in Coconut source)
    "\b": "backspace",  #83 (line in Coconut source)
    "\t": "tab",  #84 (line in Coconut source)
    "\n": "newline",  #85 (line in Coconut source)
    "\v": "vertical tab",  #86 (line in Coconut source)
    "\f": "form feed",  #87 (line in Coconut source)
    "\r": "carriage return",  #88 (line in Coconut source)
    "\x0e": "shift out",  #89 (line in Coconut source)
    "\x0f": "shift in",  #90 (line in Coconut source)
    "\x10": "data link escape",  #91 (line in Coconut source)
    "\x11": "device control one",  #92 (line in Coconut source)
    "\x12": "device control two",  #93 (line in Coconut source)
    "\x13": "device control three",  #94 (line in Coconut source)
    "\x14": "device control four",  #95 (line in Coconut source)
    "\x15": "negative acknowledge",  #96 (line in Coconut source)
    "\x16": "synchronous idle",  #97 (line in Coconut source)
    "\x17": "end of transmission block",  #98 (line in Coconut source)
    "\x18": "cancel",  #99 (line in Coconut source)
    "\x19": "end of medium",  #100 (line in Coconut source)
    "\x1a": "substitute",  #101 (line in Coconut source)
    "\x1b": "escape",  #102 (line in Coconut source)
    "\x1c": "file separator",  #103 (line in Coconut source)
    "\x1d": "group separator",  #104 (line in Coconut source)
    "\x1e": "record separator",  #105 (line in Coconut source)
    "\x1f": "unit separator",  #106 (line in Coconut source)
    "\x7f": "delete",  #107 (line in Coconut source)
    "\xa0": "non-breaking space"}  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def tokensLength(toks: T.Any) -> int:  #112 (line in Coconut source)
    """
    tokensLength :: VisualStream s => NonEmpty (Token s) -> Int
    -- how many columns some tokens take up
    """  #116 (line in Coconut source)
    if (isinstance)(toks, str):  #117 (line in Coconut source)
        return _coconut_tail_call_of(stringLength)(toks)  #117 (line in Coconut source)
    return len(toks)  #117 (line in Coconut source)


# Finding positions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokensLength)  #112 (line in Coconut source)


class _Source(_coconut.typing.NamedTuple("_Source", [("inp", 'T.Any'), ("base", 'int'), ("offset", 'int'), ("pos", 'SourcePos'), ("tab_width", 'int'), ("prefix", 'str')])):  #123 (line in Coconut source)
    """
    A PosState whose input starts at the offset base rather than its own, so
    that moving on to later offsets doesn't copy the rest of the input.
    """  #127 (line in Coconut source)


    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('inp', 'base', 'offset', 'pos', 'tab_width', 'prefix')  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        inp: T.Any  #123 (line in Coconut source)
        base: int  #123 (line in Coconut source)
        offset: int  #123 (line in Coconut source)
        pos: SourcePos  #123 (line in Coconut source)
        tab_width: int  #123 (line in Coconut source)
        prefix: str  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inp, base, offset, pos, tab_width, prefix,) = _coconut.data_field_getters(6)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inp', 'base', 'offset', 'pos', 'tab_width', 'prefix'))  #123 (line in Coconut source)

def _source(pst: PosState) -> _Source:  #130 (line in Coconut source)
    return _Source(  #131 (line in Coconut source)
        pst.pstateInput,  #132 (line in Coconut source)
        pst.pstateOffset,  #133 (line in Coconut source)
        pst.pstateOffset,  #134 (line in Coconut source)
        pst.pstateSourcePos,  #135 (line in Coconut source)
        pst.pstateTabWidth,  #136 (line in Coconut source)
        pst.pstateLinePrefix)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_source)  #130 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _pos_state(src: _Source) -> PosState:  #141 (line in Coconut source)
    return _coconut_tail_call_of(PosState)(src.inp[src.offset - src.base:], src.offset, src.pos, src.tab_width, src.prefix)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pos_state)  #141 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    def _text(chunk: T.Any) -> Maybe[str]:  #145 (line in Coconut source)
        """Some of the input as a str, if it's text."""  #145 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    @_coconut_match_params('0 chunk', {"chunk": 'T.Any', "return": 'Maybe[str]'})  #146 (line in Coconut source)
    def _text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)
        """Some of the input as a str, if it's text."""  #145 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #145 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #145 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #145 (line in Coconut source)
        if not _coconut_match_check_1:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_set_name_chunk = _coconut_sentinel  #148 (line in Coconut source)
                chunk = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("chunk" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("chunk")  #148 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, str):  #148 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_3  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_1 = True  #148 (line in Coconut source)
            if _coconut_match_check_1:  #148 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #148 (line in Coconut source)

                return _coconut_tail_call_of(Just)(chunk)  #148 (line in Coconut source)

        if not _coconut_match_check_1:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #149 (line in Coconut source)
                _coconut_match_set_name_chunk = _coconut_sentinel  #149 (line in Coconut source)
                chunk = _coconut_sentinel  #149 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("chunk" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("chunk")  #149 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, bytes):  #149 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_4  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_1 = True  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #149 (line in Coconut source)

                return _coconut_tail_call_of(Just)(chunk.decode("latin-1"))  #149 (line in Coconut source)

        if not _coconut_match_check_1:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #150 (line in Coconut source)
            if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)

                return nothing  #150 (line in Coconut source)



        if _coconut_match_check_1 is False:  #145 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _text:', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)




def _advance(tab_width: int, column: int, c: str) -> int:  #153 (line in Coconut source)
    return column + tab_width - (column - 1) % tab_width if c == "\t" else column + charLength(c)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #153 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def _move_to(offset: int, src: _Source) -> _Source:  #157 (line in Coconut source)
    """src at a later offset."""  #158 (line in Coconut source)
    _coconut_case_match_to_0 = _text(src.inp[src.offset - src.base:offset - src.base])  #159 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
    if TYPE_CHECKING:  #160 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #160 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #160 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #160 (line in Coconut source)
            _coconut_case_match_check_0 = True  #160 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
        return _coconut_tail_call_of(src._replace)(  #161 (line in Coconut source)
            offset=max(offset, src.offset), pos=_token_pos(offset, src), prefix="")  #162 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #164 (line in Coconut source)
        if TYPE_CHECKING:  #164 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #164 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #164 (line in Coconut source)
            text = _coconut_sentinel  #164 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #164 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #164 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_6[0]  #164 (line in Coconut source)
                _coconut_case_match_check_0 = True  #164 (line in Coconut source)
        if _coconut_case_match_check_0:  #164 (line in Coconut source)
            text = _coconut_match_set_name_text  #164 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #164 (line in Coconut source)
            newlines = text.count("\n")  #165 (line in Coconut source)
            last_line = text[text.rfind("\n") + 1:]  #166 (line in Coconut source)
            start = pos1 if newlines else src.pos.sourceColumn  #167 (line in Coconut source)
            return _coconut_tail_call_of(src._replace)(  #168 (line in Coconut source)
                offset=max(offset, src.offset),  #169 (line in Coconut source)
                pos=SourcePos(  #170 (line in Coconut source)
                    src.pos.sourceName,  #171 (line in Coconut source)
                    src.pos.sourceLine + newlines,  #172 (line in Coconut source)
                    start + len(last_line) if last_line.isascii() and last_line.isprintable()  #173 (line in Coconut source)
                    else reduce(_coconut_partial(_advance, src.tab_width), last_line, start)),  #174 (line in Coconut source)
                prefix=last_line if newlines else src.prefix + last_line)  #176 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #159 (line in Coconut source)
        if TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #159 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #159 (line in Coconut source)
                _coconut.match_already_handled()  #159 (line in Coconut source)
            else:  #159 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #159 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #159 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_move_to)  #157 (line in Coconut source)


def _moves(offsets: _coconut.typing.Iterable[int], src: _Source) -> T.List[_Source]:  #180 (line in Coconut source)
    """src at each of some increasing offsets."""  #181 (line in Coconut source)
    return list(scan(lambda acc, offset: _move_to(offset, acc), T.cast(T.Any, offsets), src))[1:]  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moves)  #180 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _token_pos(offset: int, src: _Source) -> SourcePos:  #185 (line in Coconut source)
    """The position of the token at offset (or at the end, of the last one)."""  #186 (line in Coconut source)
    _coconut_where_at_0 = min(offset - src.base, len(src.inp) - 1)  #191 (line in Coconut source)
    _coconut_where_tok_0 = src.inp[_coconut_where_at_0:_coconut_where_at_0 + 1] if _coconut_where_at_0 >= 0 else ()  #192 (line in Coconut source)


    if _coconut_where_tok_0 and (defines)(_coconut_where_tok_0[0], "__sourcePos__"):  #188 (line in Coconut source)
        return _coconut_tail_call_of(method(_coconut_where_tok_0[0], "__sourcePos__"))()  #188 (line in Coconut source)
    return _coconut_tail_call_of(src.pos._replace)(sourceColumn=src.pos.sourceColumn + max(offset - src.offset, 0))  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token_pos)  #185 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def _line_at(src: _Source) -> Maybe[str]:  #195 (line in Coconut source)
    """The whole line that src is on, if the input is text."""  #196 (line in Coconut source)
    start = src.offset - src.base  #197 (line in Coconut source)
    _coconut_case_match_to_1 = _text(src.inp[start:_line_end(src.inp, start)])  #198 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #199 (line in Coconut source)
    if TYPE_CHECKING:  #199 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #199 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #199 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #199 (line in Coconut source)
            _coconut_case_match_check_1 = True  #199 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #199 (line in Coconut source)
        return nothing  #200 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #201 (line in Coconut source)
        if TYPE_CHECKING:  #201 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #201 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #201 (line in Coconut source)
            rest = _coconut_sentinel  #201 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #201 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #201 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_8[0]  #201 (line in Coconut source)
                _coconut_case_match_check_1 = True  #201 (line in Coconut source)
        if _coconut_case_match_check_1:  #201 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #201 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #201 (line in Coconut source)
            return _coconut_tail_call_of(Just)(_expand_tabs(src.tab_width, src.prefix + rest) or "<empty line>")  #202 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #198 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #198 (line in Coconut source)
                _coconut.match_already_handled()  #198 (line in Coconut source)
            else:  #198 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #198 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #198 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_at)  #195 (line in Coconut source)


if TYPE_CHECKING:  #205 (line in Coconut source)
    def _line_end(inp: T.Any, start: int) -> int:  #205 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    @_coconut_match_params('0 inp, start', {"inp": 'T.Any', "start": 'int', "return": 'int'})  #205 (line in Coconut source)
    def _line_end(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

        if TYPE_CHECKING:  #205 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #205 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #205 (line in Coconut source)
        if not _coconut_match_check_2:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if TYPE_CHECKING:  #207 (line in Coconut source)
                _coconut_match_set_name_inp = _coconut_sentinel  #207 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #207 (line in Coconut source)
                inp = _coconut_sentinel  #207 (line in Coconut source)
                start = _coconut_sentinel  #207 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("inp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("inp")  #207 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #207 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, str):  #207 (line in Coconut source)
                    _coconut_match_set_name_inp = _coconut_match_temp_9  #207 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_10  #207 (line in Coconut source)
                    if not _coconut_match_kwargs:  #207 (line in Coconut source)
                        _coconut_match_check_2 = True  #207 (line in Coconut source)
            if _coconut_match_check_2:  #207 (line in Coconut source)
                inp = _coconut_match_set_name_inp  #207 (line in Coconut source)
                start = _coconut_match_set_name_start  #207 (line in Coconut source)

                return (lambda end: end if end >= 0 else len(inp))(inp.find("\n", start))  #207 (line in Coconut source)

        if not _coconut_match_check_2:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #208 (line in Coconut source)
                _coconut_match_set_name_inp = _coconut_sentinel  #208 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #208 (line in Coconut source)
                inp = _coconut_sentinel  #208 (line in Coconut source)
                start = _coconut_sentinel  #208 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("inp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("inp")  #208 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #208 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, bytes):  #208 (line in Coconut source)
                    _coconut_match_set_name_inp = _coconut_match_temp_11  #208 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_12  #208 (line in Coconut source)
                    if not _coconut_match_kwargs:  #208 (line in Coconut source)
                        _coconut_match_check_2 = True  #208 (line in Coconut source)
            if _coconut_match_check_2:  #208 (line in Coconut source)
                inp = _coconut_match_set_name_inp  #208 (line in Coconut source)
                start = _coconut_match_set_name_start  #208 (line in Coconut source)

                return (lambda end: end if end >= 0 else len(inp))(inp.find(b"\n", start))  #208 (line in Coconut source)

        if not _coconut_match_check_2:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #209 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #209 (line in Coconut source)
                start = _coconut_sentinel  #209 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #209 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_13  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_2 = True  #209 (line in Coconut source)
            if _coconut_match_check_2:  #209 (line in Coconut source)
                start = _coconut_match_set_name_start  #209 (line in Coconut source)

                return start  #209 (line in Coconut source)



        if _coconut_match_check_2 is False:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _line_end:', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)




def _expand_tabs(tab_width: int, s: str) -> str:  #212 (line in Coconut source)
    return reduce(lambda line, piece: line + " " * (tab_width - stringLength(line) % tab_width) + piece, s.split("\t"))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand_tabs)  #212 (line in Coconut source)


def reachOffset(offset: int, pst: PosState) -> (_coconut.typing.Tuple[Maybe[str], PosState]):  #216 (line in Coconut source)
    """
    reachOffset :: TraversableStream s => Int -> PosState s -> (Maybe String, PosState s)
    -- the state at a later offset, and the line that it's on (if the input
    --  is text), with tabs expanded
    """  #221 (line in Coconut source)
    _coconut_where_src_0 = _move_to(offset, _source(pst))  #223 (line in Coconut source)


    return (_line_at(_coconut_where_src_0), _pos_state(_coconut_where_src_0))  #222 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachOffset)  #216 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def reachOffsetNoLine(offset: int, pst: PosState) -> PosState:  #226 (line in Coconut source)
    """
    reachOffsetNoLine :: TraversableStream s => Int -> PosState s -> PosState s
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(_pos_state)(_move_to(offset, _source(pst)))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachOffsetNoLine)  #226 (line in Coconut source)


__all__ = [  #233 (line in Coconut source)
    "take1_",  #234 (line in Coconut source)
    "takeN_",  #235 (line in Coconut source)
    "takeWhile_",  #236 (line in Coconut source)
    "showTokens",  #237 (line in Coconut source)
    "tokensLength",  #238 (line in Coconut source)
    "reachOffset",  #239 (line in Coconut source)
    "reachOffsetNoLine"]  #240 (line in Coconut source)
