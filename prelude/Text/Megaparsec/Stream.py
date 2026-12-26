#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x12300b2b

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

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

        if toks == "\r\n":  #64 (line in Coconut source)
            return "crlf newline"  #64 (line in Coconut source)
        if toks == " ":  #65 (line in Coconut source)
            return "space"  #65 (line in Coconut source)
        if _coconut.isinstance(toks, str):  #66 (line in Coconut source)
            _coconut_case_toks_0 = toks  #67 (line in Coconut source)
            return (_char_names.get(_coconut_case_toks_0, f"'{_coconut_case_toks_0}'") if len(_coconut_case_toks_0) == 1  #67 (line in Coconut source)
                else '"' + "".join(  #68 (line in Coconut source)
                    (f"<{_char_names[c]}>" if c in _char_names else c for c in _coconut_case_toks_0)  #69 (line in Coconut source)
                ) + '"')  #70 (line in Coconut source)
        if _coconut.isinstance(toks, bytes):  #72 (line in Coconut source)
            _coconut_case_toks_1 = toks  #72 (line in Coconut source)
            return showTokens(_coconut_case_toks_1.decode("latin-1"))  #72 (line in Coconut source)
        return " ".join(map(str, toks))  #73 (line in Coconut source)


else:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    @_coconut_match_params('0 toks', {"toks": 'T.Any', "return": 'str'})  #58 (line in Coconut source)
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
                if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                    if _coconut_match_args[0] == " ":  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
                if _coconut_match_check_0:  #65 (line in Coconut source)

                    return "space"  #65 (line in Coconut source)

            if not _coconut_match_check_0:  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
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
                    return '"' + "".join(  #68 (line in Coconut source)
                            (f"<{_char_names[c]}>" if c in _char_names else c for c in toks)  #69 (line in Coconut source)
                        ) + '"'  #70 (line in Coconut source)

            if not _coconut_match_check_0:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("toks" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("toks")  #72 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, bytes):  #72 (line in Coconut source)
                        _coconut_match_set_name_toks = _coconut_match_temp_1  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    toks = _coconut_match_set_name_toks  #72 (line in Coconut source)

                    try:  #72 (line in Coconut source)
                        _coconut_tre_check_0 = showTokens is _coconut_recursive_func_0  #72 (line in Coconut source)
                    except _coconut.NameError:  #72 (line in Coconut source)
                        _coconut_tre_check_0 = False  #72 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #72 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(toks.decode("latin-1"))  #72 (line in Coconut source)
                        continue  #72 (line in Coconut source)
                    else:  #72 (line in Coconut source)
                        return _coconut_tail_call_of(showTokens)(toks.decode("latin-1"))  #72 (line in Coconut source)


            if not _coconut_match_check_0:  #73 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("toks" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("toks")  #73 (line in Coconut source)
                    _coconut_match_set_name_toks = _coconut_match_temp_2  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_0 = True  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    toks = _coconut_match_set_name_toks  #73 (line in Coconut source)

                    return " ".join(map(str, toks))  #73 (line in Coconut source)



            if _coconut_match_check_0 is False:  #58 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def showTokens', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
            return None  #58 (line in Coconut source)

    _coconut_recursive_func_0 = showTokens  #58 (line in Coconut source)



_char_names: T.Dict[str, str] = {  #76 (line in Coconut source)
    "\0": "null",  #77 (line in Coconut source)
    "\x01": "start of heading",  #78 (line in Coconut source)
    "\x02": "start of text",  #79 (line in Coconut source)
    "\x03": "end of text",  #80 (line in Coconut source)
    "\x04": "end of transmission",  #81 (line in Coconut source)
    "\x05": "enquiry",  #82 (line in Coconut source)
    "\x06": "acknowledge",  #83 (line in Coconut source)
    "\a": "bell",  #84 (line in Coconut source)
    "\b": "backspace",  #85 (line in Coconut source)
    "\t": "tab",  #86 (line in Coconut source)
    "\n": "newline",  #87 (line in Coconut source)
    "\v": "vertical tab",  #88 (line in Coconut source)
    "\f": "form feed",  #89 (line in Coconut source)
    "\r": "carriage return",  #90 (line in Coconut source)
    "\x0e": "shift out",  #91 (line in Coconut source)
    "\x0f": "shift in",  #92 (line in Coconut source)
    "\x10": "data link escape",  #93 (line in Coconut source)
    "\x11": "device control one",  #94 (line in Coconut source)
    "\x12": "device control two",  #95 (line in Coconut source)
    "\x13": "device control three",  #96 (line in Coconut source)
    "\x14": "device control four",  #97 (line in Coconut source)
    "\x15": "negative acknowledge",  #98 (line in Coconut source)
    "\x16": "synchronous idle",  #99 (line in Coconut source)
    "\x17": "end of transmission block",  #100 (line in Coconut source)
    "\x18": "cancel",  #101 (line in Coconut source)
    "\x19": "end of medium",  #102 (line in Coconut source)
    "\x1a": "substitute",  #103 (line in Coconut source)
    "\x1b": "escape",  #104 (line in Coconut source)
    "\x1c": "file separator",  #105 (line in Coconut source)
    "\x1d": "group separator",  #106 (line in Coconut source)
    "\x1e": "record separator",  #107 (line in Coconut source)
    "\x1f": "unit separator",  #108 (line in Coconut source)
    "\x7f": "delete",  #109 (line in Coconut source)
    "\xa0": "non-breaking space"}  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def tokensLength(toks: T.Any) -> int:  #114 (line in Coconut source)
    """
    tokensLength :: VisualStream s => NonEmpty (Token s) -> Int
    -- how many columns some tokens take up
    """  #118 (line in Coconut source)
    if (isinstance)(toks, str):  #119 (line in Coconut source)
        return _coconut_tail_call_of(stringLength)(toks)  #119 (line in Coconut source)
    return len(toks)  #119 (line in Coconut source)


# Finding positions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokensLength)  #114 (line in Coconut source)


class _Source(_coconut.NamedTuple("_Source", [("inp", 'T.Any'), ("base", 'int'), ("offset", 'int'), ("pos", 'SourcePos'), ("tab_width", 'int'), ("prefix", 'str')])):  #125 (line in Coconut source)
    """
    A PosState whose input starts at the offset base rather than its own, so
    that moving on to later offsets doesn't copy the rest of the input.
    """  #136 (line in Coconut source)


    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ('inp', 'base', 'offset', 'pos', 'tab_width', 'prefix')  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        inp: T.Any  #125 (line in Coconut source)
        base: int  #125 (line in Coconut source)
        offset: int  #125 (line in Coconut source)
        pos: SourcePos  #125 (line in Coconut source)
        tab_width: int  #125 (line in Coconut source)
        prefix: str  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inp, base, offset, pos, tab_width, prefix,) = _coconut.data_field_getters(6)  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inp', 'base', 'offset', 'pos', 'tab_width', 'prefix'))  #125 (line in Coconut source)

def _source(pst: PosState) -> _Source:  #139 (line in Coconut source)
    return _Source(  #140 (line in Coconut source)
        pst.pstateInput,  #141 (line in Coconut source)
        pst.pstateOffset,  #142 (line in Coconut source)
        pst.pstateOffset,  #143 (line in Coconut source)
        pst.pstateSourcePos,  #144 (line in Coconut source)
        pst.pstateTabWidth,  #145 (line in Coconut source)
        pst.pstateLinePrefix)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_source)  #139 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _pos_state(src: _Source) -> PosState:  #150 (line in Coconut source)
    return _coconut_tail_call_of(PosState)(  #151 (line in Coconut source)
        src.inp[src.offset - src.base:], src.offset, src.pos, src.tab_width, src.prefix)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pos_state)  #150 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def _text(chunk: T.Any) -> Maybe[str]:  #156 (line in Coconut source)
        """Some of the input as a str, if it's text."""  #156 (line in Coconut source)

        if _coconut.isinstance(chunk, str):  #159 (line in Coconut source)
            _coconut_case_chunk_0 = chunk  #159 (line in Coconut source)
            return Just(_coconut_case_chunk_0)  #159 (line in Coconut source)
        if _coconut.isinstance(chunk, bytes):  #160 (line in Coconut source)
            _coconut_case_chunk_1 = chunk  #160 (line in Coconut source)
            return Just(_coconut_case_chunk_1.decode("latin-1"))  #160 (line in Coconut source)
        return nothing  #161 (line in Coconut source)


else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('0 chunk', {"chunk": 'T.Any', "return": 'Maybe[str]'})  #156 (line in Coconut source)
    def _text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
        """Some of the input as a str, if it's text."""  #156 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #156 (line in Coconut source)
        if not _coconut_match_check_1:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("chunk" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("chunk")  #159 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, str):  #159 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_3  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #159 (line in Coconut source)

                return _coconut_tail_call_of(Just)(chunk)  #159 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("chunk" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("chunk")  #160 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, bytes):  #160 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_4  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #160 (line in Coconut source)

                return _coconut_tail_call_of(Just)(chunk.decode("latin-1"))  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)

                return nothing  #161 (line in Coconut source)



        if _coconut_match_check_1 is False:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _text', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)




def _advance(tab_width: int, column: int, c: str) -> int:  #164 (line in Coconut source)
    return (  #165 (line in Coconut source)
        column + tab_width - (column - 1) % tab_width  #166 (line in Coconut source)
        if c == "\t"  #167 (line in Coconut source)
        else column + charLength(c))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #164 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _move_to(offset: int, src: _Source) -> _Source:  #172 (line in Coconut source)
    """src at a later offset."""  #173 (line in Coconut source)
    _coconut_case_match_to_0 = _text(src.inp[src.offset - src.base:offset - src.base])  #174 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #175 (line in Coconut source)
    if TYPE_CHECKING:  #175 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #175 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #175 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #175 (line in Coconut source)
            _coconut_case_match_check_0 = True  #175 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #175 (line in Coconut source)
        return _coconut_tail_call_of(src._replace)(  #176 (line in Coconut source)
            offset=max(offset, src.offset), pos=_token_pos(offset, src), prefix="")  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #179 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #179 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #179 (line in Coconut source)
            text = _coconut_sentinel  #179 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #179 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #179 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_6[0]  #179 (line in Coconut source)
                _coconut_case_match_check_0 = True  #179 (line in Coconut source)
        if _coconut_case_match_check_0:  #179 (line in Coconut source)
            text = _coconut_match_set_name_text  #179 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #179 (line in Coconut source)
            newlines = text.count("\n")  #180 (line in Coconut source)
            last_line = text[text.rfind("\n") + 1:]  #181 (line in Coconut source)
            start = pos1 if newlines else src.pos.sourceColumn  #182 (line in Coconut source)
            return _coconut_tail_call_of(src._replace)(  #183 (line in Coconut source)
                offset=max(offset, src.offset),  #184 (line in Coconut source)
                pos=SourcePos(  #185 (line in Coconut source)
                    src.pos.sourceName,  #186 (line in Coconut source)
                    src.pos.sourceLine + newlines,  #187 (line in Coconut source)
                    start + len(last_line)  #188 (line in Coconut source)
                    if last_line.isascii() and last_line.isprintable()  #189 (line in Coconut source)
                    else reduce(_coconut_partial(_advance, src.tab_width), last_line, start)),  #190 (line in Coconut source)
                prefix=last_line if newlines else src.prefix + last_line)  #192 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #174 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #174 (line in Coconut source)
                _coconut.match_already_handled()  #174 (line in Coconut source)
            else:  #174 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #174 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #174 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_move_to)  #172 (line in Coconut source)


def _moves(offsets: _coconut.typing.Iterable[int], src: _Source) -> T.List[_Source]:  #196 (line in Coconut source)
    """src at each of some increasing offsets."""  #197 (line in Coconut source)
    return list(scan(lambda acc, offset: _move_to(offset, acc), T.cast(T.Any, offsets), src))[1:]  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moves)  #196 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def _token_pos(offset: int, src: _Source) -> SourcePos:  #201 (line in Coconut source)
    """The position of the token at offset (or at the end, of the last one)."""  #202 (line in Coconut source)
    _coconut_where_at_0 = min(offset - src.base, len(src.inp) - 1)  #209 (line in Coconut source)
    _coconut_where_tok_0 = src.inp[_coconut_where_at_0:_coconut_where_at_0 + 1] if _coconut_where_at_0 >= 0 else ()  #210 (line in Coconut source)


    if _coconut_where_tok_0 and (defines)(_coconut_where_tok_0[0], "__sourcePos__"):  #204 (line in Coconut source)
        return _coconut_tail_call_of(method(_coconut_where_tok_0[0], "__sourcePos__"))()  #204 (line in Coconut source)
    return _coconut_tail_call_of(src.pos._replace)(  #205 (line in Coconut source)
            sourceColumn=src.pos.sourceColumn + max(offset - src.offset, 0))  #206 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token_pos)  #201 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def _line_at(src: _Source) -> Maybe[str]:  #213 (line in Coconut source)
    """The whole line that src is on, if the input is text."""  #214 (line in Coconut source)
    start = src.offset - src.base  #215 (line in Coconut source)
    _coconut_case_match_to_1 = _text(src.inp[start:_line_end(src.inp, start)])  #216 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #217 (line in Coconut source)
    if TYPE_CHECKING:  #217 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #217 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #217 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #217 (line in Coconut source)
            _coconut_case_match_check_1 = True  #217 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #217 (line in Coconut source)
        return nothing  #218 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #219 (line in Coconut source)
        if TYPE_CHECKING:  #219 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #219 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #219 (line in Coconut source)
            rest = _coconut_sentinel  #219 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #219 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #219 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #219 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_8[0]  #219 (line in Coconut source)
                _coconut_case_match_check_1 = True  #219 (line in Coconut source)
        if _coconut_case_match_check_1:  #219 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #219 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #219 (line in Coconut source)
            return _coconut_tail_call_of(Just)(_expand_tabs(src.tab_width, src.prefix + rest) or "<empty line>")  #220 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #216 (line in Coconut source)
        if TYPE_CHECKING:  #216 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #216 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #216 (line in Coconut source)
                _coconut.match_already_handled()  #216 (line in Coconut source)
            else:  #216 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #216 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_at)  #213 (line in Coconut source)


if TYPE_CHECKING:  #223 (line in Coconut source)
    def _line_end(inp: T.Any, start: int) -> int:  #223 (line in Coconut source)

        if _coconut.isinstance(inp, str):  #225 (line in Coconut source)
            _coconut_case_inp_0 = inp  #226 (line in Coconut source)
            return ((lambda end: end if end >= 0 else len(_coconut_case_inp_0))(_coconut_case_inp_0.find("\n", start)))  #226 (line in Coconut source)
        if _coconut.isinstance(inp, bytes):  #228 (line in Coconut source)
            _coconut_case_inp_1 = inp  #229 (line in Coconut source)
            return ((lambda end: end if end >= 0 else len(_coconut_case_inp_1))(_coconut_case_inp_1.find(b"\n", start)))  #229 (line in Coconut source)
        return start  #231 (line in Coconut source)


else:  #223 (line in Coconut source)
    @_coconut_match_params('0 inp, start', {"inp": 'T.Any', "start": 'int', "return": 'int'})  #223 (line in Coconut source)
    def _line_end(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #223 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #223 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #223 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #223 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #223 (line in Coconut source)
        if not _coconut_match_check_2:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("inp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("inp")  #225 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #225 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, str):  #225 (line in Coconut source)
                    _coconut_match_set_name_inp = _coconut_match_temp_9  #225 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_10  #225 (line in Coconut source)
                    if not _coconut_match_kwargs:  #225 (line in Coconut source)
                        _coconut_match_check_2 = True  #225 (line in Coconut source)
            if _coconut_match_check_2:  #225 (line in Coconut source)
                inp = _coconut_match_set_name_inp  #225 (line in Coconut source)
                start = _coconut_match_set_name_start  #225 (line in Coconut source)

                return ((lambda end: end if end >= 0 else len(inp))(inp.find("\n", start)))  #226 (line in Coconut source)

        if not _coconut_match_check_2:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("inp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("inp")  #228 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #228 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, bytes):  #228 (line in Coconut source)
                    _coconut_match_set_name_inp = _coconut_match_temp_11  #228 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_12  #228 (line in Coconut source)
                    if not _coconut_match_kwargs:  #228 (line in Coconut source)
                        _coconut_match_check_2 = True  #228 (line in Coconut source)
            if _coconut_match_check_2:  #228 (line in Coconut source)
                inp = _coconut_match_set_name_inp  #228 (line in Coconut source)
                start = _coconut_match_set_name_start  #228 (line in Coconut source)

                return ((lambda end: end if end >= 0 else len(inp))(inp.find(b"\n", start)))  #229 (line in Coconut source)

        if not _coconut_match_check_2:  #231 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #231 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #231 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_13  #231 (line in Coconut source)
                if not _coconut_match_kwargs:  #231 (line in Coconut source)
                    _coconut_match_check_2 = True  #231 (line in Coconut source)
            if _coconut_match_check_2:  #231 (line in Coconut source)
                start = _coconut_match_set_name_start  #231 (line in Coconut source)

                return start  #231 (line in Coconut source)



        if _coconut_match_check_2 is False:  #223 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _line_end', _coconut_match_args, _coconut_match_kwargs)  #223 (line in Coconut source)




def _expand_tabs(tab_width: int, s: str) -> str:  #234 (line in Coconut source)
    return reduce(  #235 (line in Coconut source)
        lambda line, piece: line + " " * (  #236 (line in Coconut source)
            tab_width - stringLength(line) % tab_width  #237 (line in Coconut source)
        ) + piece,  #238 (line in Coconut source)
        s.split("\t"))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand_tabs)  #234 (line in Coconut source)


def reachOffset(offset: int, pst: PosState) -> (_coconut.typing.Tuple[Maybe[str], PosState]):  #243 (line in Coconut source)
    """
    reachOffset :: TraversableStream s => Int -> PosState s -> (Maybe String, PosState s)
    -- the state at a later offset, and the line that it's on (if the input
    --  is text), with tabs expanded
    """  #248 (line in Coconut source)
    _coconut_where_src_0 = _move_to(offset, _source(pst))  #250 (line in Coconut source)


    return (_line_at(_coconut_where_src_0), _pos_state(_coconut_where_src_0))  #249 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachOffset)  #243 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def reachOffsetNoLine(offset: int, pst: PosState) -> PosState:  #253 (line in Coconut source)
    """
    reachOffsetNoLine :: TraversableStream s => Int -> PosState s -> PosState s
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(_pos_state)(_move_to(offset, _source(pst)))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachOffsetNoLine)  #253 (line in Coconut source)


__all__ = [  #260 (line in Coconut source)
    "take1_",  #261 (line in Coconut source)
    "takeN_",  #262 (line in Coconut source)
    "takeWhile_",  #263 (line in Coconut source)
    "showTokens",  #264 (line in Coconut source)
    "tokensLength",  #265 (line in Coconut source)
    "reachOffset",  #266 (line in Coconut source)
    "reachOffsetNoLine"]  #267 (line in Coconut source)
