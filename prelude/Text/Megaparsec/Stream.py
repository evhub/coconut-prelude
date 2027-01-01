#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x688f727e

# Compiled with Coconut version 3.4.0-post_dev140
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

Without it, the position of a token is its index in the sequence. Two more
methods of tokens and one of the sequence itself (whose slices need to have
it too) make the errors as good as those of a parser of text:

    def __endPos__(self) = self.end            # where the token ends, for errors at the end of the input
    def __tokenLength__(self) = len(self.text) # how many columns to underline
    def __sourceLine__(self, n) = Just(line)   # the text of line n, to show above the error
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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

from prelude.base.instances import defines  #25 (line in Coconut source)
from prelude.base.instances import method  #25 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Nothing  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import SourcePos  #27 (line in Coconut source)
from prelude.Text.Megaparsec.Pos import pos1  #27 (line in Coconut source)
from prelude.Text.Megaparsec.State import PosState  #28 (line in Coconut source)
from prelude.Text.Megaparsec.Unicode import charLength  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Unicode import stringLength  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def take1_(inp: T.Any) -> Maybe[T.Any]:  #32 (line in Coconut source)
    """
    take1_ :: Stream s => s -> Maybe (Token s, s)
    """  #35 (line in Coconut source)
    if len(inp):  #36 (line in Coconut source)
        return _coconut_tail_call_of(Just)((inp[0], inp[1:]))  #36 (line in Coconut source)
    return nothing  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take1_)  #32 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def takeN_(n: int, inp: T.Any) -> Maybe[T.Any]:  #39 (line in Coconut source)
    """
    takeN_ :: Stream s => Int -> s -> Maybe (Tokens s, s)
    -- the first n tokens (fewer if there aren't that many), and the rest;
    --  Nothing if n is positive but there aren't any
    """  #44 (line in Coconut source)
    if n > 0 and not len(inp):  #45 (line in Coconut source)
        return nothing  #45 (line in Coconut source)
    return _coconut_tail_call_of(Just)((inp[:max(n, 0)], inp[max(n, 0):]))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeN_)  #39 (line in Coconut source)


def takeWhile_(pred: _coconut.typing.Callable[[T.Any], bool], inp: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #48 (line in Coconut source)
    """
    takeWhile_ :: Stream s => (Token s -> Bool) -> s -> (Tokens s, s)
    """  #51 (line in Coconut source)
    _coconut_where_end_0 = _span(pred, inp, 0)  #53 (line in Coconut source)


    return (inp[:_coconut_where_end_0], inp[_coconut_where_end_0:])  #52 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile_)  #48 (line in Coconut source)


def _span(pred: _coconut.typing.Callable[[T.Any], bool], inp: T.Any, start: int) -> int:  #56 (line in Coconut source)
    """The index of the first token from start on that doesn't satisfy pred."""  #57 (line in Coconut source)
    return next((i for i in range(start, len(inp)) if not pred(inp[i])), len(inp))  #58 (line in Coconut source)


# Showing tokens:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span)  #56 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def showTokens(toks: T.Any) -> str:  #64 (line in Coconut source)
        """
    showTokens :: VisualStream s => NonEmpty (Token s) -> String
    -- how error messages show some tokens: 'a', "abc", newline, ...
    """  #64 (line in Coconut source)

        if toks == "\r\n":  #70 (line in Coconut source)
            return "crlf newline"  #70 (line in Coconut source)
        if toks == " ":  #71 (line in Coconut source)
            return "space"  #71 (line in Coconut source)
        if _coconut.isinstance(toks, str):  #72 (line in Coconut source)
            _coconut_case_toks_0 = toks  #73 (line in Coconut source)
            return (_char_names.get(_coconut_case_toks_0, f"'{_coconut_case_toks_0}'") if len(_coconut_case_toks_0) == 1  #73 (line in Coconut source)
                else '"' + "".join(  #74 (line in Coconut source)
                    [f"<{_char_names[c]}>" if c in _char_names else c for c in _coconut_case_toks_0]  #75 (line in Coconut source)
                ) + '"')  #76 (line in Coconut source)
        if _coconut.isinstance(toks, bytes):  #78 (line in Coconut source)
            _coconut_case_toks_1 = toks  #78 (line in Coconut source)
            return showTokens(_coconut_case_toks_1.decode("latin-1"))  #78 (line in Coconut source)
        return " ".join(_coconut.map(str, toks))  #79 (line in Coconut source)


else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('0 toks', {"toks": 'T.Any', "return": 'str'})  #64 (line in Coconut source)
    def showTokens(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
        """
    showTokens :: VisualStream s => NonEmpty (Token s) -> String
    -- how error messages show some tokens: 'a', "abc", newline, ...
    """  #64 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #64 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #64 (line in Coconut source)
        while True:  #64 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
            if not _coconut_match_check_0:  #70 (line in Coconut source)
                if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                    if _coconut_match_args[0] == "\r\n":  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)

                    return "crlf newline"  #70 (line in Coconut source)

            if not _coconut_match_check_0:  #71 (line in Coconut source)
                if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                    if _coconut_match_args[0] == " ":  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_0 = True  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)

                    return "space"  #71 (line in Coconut source)

            if not _coconut_match_check_0:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("toks" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("toks")  #72 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_0, str):  #72 (line in Coconut source)
                        _coconut_match_set_name_toks = _coconut_match_temp_0  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    toks = _coconut_match_set_name_toks  #72 (line in Coconut source)

                    if len(toks) == 1:  #73 (line in Coconut source)
                        return _coconut_tail_call_of(_char_names.get)(toks, f"'{toks}'")  #73 (line in Coconut source)
                    return '"' + "".join(  #74 (line in Coconut source)
                            [f"<{_char_names[c]}>" if c in _char_names else c for c in toks]  #75 (line in Coconut source)
                        ) + '"'  #76 (line in Coconut source)

            if not _coconut_match_check_0:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("toks" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("toks")  #78 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_1, bytes):  #78 (line in Coconut source)
                        _coconut_match_set_name_toks = _coconut_match_temp_1  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
                if _coconut_match_check_0:  #78 (line in Coconut source)
                    toks = _coconut_match_set_name_toks  #78 (line in Coconut source)

                    try:  #78 (line in Coconut source)
                        _coconut_tre_check_0 = showTokens is _coconut_recursive_func_0  #78 (line in Coconut source)
                    except _coconut.NameError:  #78 (line in Coconut source)
                        _coconut_tre_check_0 = False  #78 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #78 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(toks.decode("latin-1"))  #78 (line in Coconut source)
                        continue  #78 (line in Coconut source)
                    else:  #78 (line in Coconut source)
                        return _coconut_tail_call_of(showTokens)(toks.decode("latin-1"))  #78 (line in Coconut source)


            if not _coconut_match_check_0:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("toks" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("toks")  #79 (line in Coconut source)
                    _coconut_match_set_name_toks = _coconut_match_temp_2  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_0 = True  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)
                    toks = _coconut_match_set_name_toks  #79 (line in Coconut source)

                    return " ".join(_coconut.map(str, toks))  #79 (line in Coconut source)



            if _coconut_match_check_0 is False:  #64 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def showTokens', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)
            return None  #64 (line in Coconut source)

    _coconut_recursive_func_0 = showTokens  #64 (line in Coconut source)



_char_names: T.Dict[str, str] = {  #82 (line in Coconut source)
    "\0": "null",  #83 (line in Coconut source)
    "\x01": "start of heading",  #84 (line in Coconut source)
    "\x02": "start of text",  #85 (line in Coconut source)
    "\x03": "end of text",  #86 (line in Coconut source)
    "\x04": "end of transmission",  #87 (line in Coconut source)
    "\x05": "enquiry",  #88 (line in Coconut source)
    "\x06": "acknowledge",  #89 (line in Coconut source)
    "\a": "bell",  #90 (line in Coconut source)
    "\b": "backspace",  #91 (line in Coconut source)
    "\t": "tab",  #92 (line in Coconut source)
    "\n": "newline",  #93 (line in Coconut source)
    "\v": "vertical tab",  #94 (line in Coconut source)
    "\f": "form feed",  #95 (line in Coconut source)
    "\r": "carriage return",  #96 (line in Coconut source)
    "\x0e": "shift out",  #97 (line in Coconut source)
    "\x0f": "shift in",  #98 (line in Coconut source)
    "\x10": "data link escape",  #99 (line in Coconut source)
    "\x11": "device control one",  #100 (line in Coconut source)
    "\x12": "device control two",  #101 (line in Coconut source)
    "\x13": "device control three",  #102 (line in Coconut source)
    "\x14": "device control four",  #103 (line in Coconut source)
    "\x15": "negative acknowledge",  #104 (line in Coconut source)
    "\x16": "synchronous idle",  #105 (line in Coconut source)
    "\x17": "end of transmission block",  #106 (line in Coconut source)
    "\x18": "cancel",  #107 (line in Coconut source)
    "\x19": "end of medium",  #108 (line in Coconut source)
    "\x1a": "substitute",  #109 (line in Coconut source)
    "\x1b": "escape",  #110 (line in Coconut source)
    "\x1c": "file separator",  #111 (line in Coconut source)
    "\x1d": "group separator",  #112 (line in Coconut source)
    "\x1e": "record separator",  #113 (line in Coconut source)
    "\x1f": "unit separator",  #114 (line in Coconut source)
    "\x7f": "delete",  #115 (line in Coconut source)
    "\xa0": "non-breaking space"}  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def tokensLength(toks: T.Any) -> int:  #120 (line in Coconut source)
    """
    tokensLength :: VisualStream s => NonEmpty (Token s) -> Int
    -- how many columns some tokens take up
    """  #124 (line in Coconut source)
    if (_coconut.isinstance)(toks, str):  #125 (line in Coconut source)
        return _coconut_tail_call_of(stringLength)(toks)  #125 (line in Coconut source)
    return sum(map(_token_length, toks))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokensLength)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _token_length(tok: T.Any) -> int:  #128 (line in Coconut source)
    if (defines)(tok, "__tokenLength__"):  #129 (line in Coconut source)
        return _coconut_tail_call_of(method(tok, "__tokenLength__"))()  #129 (line in Coconut source)
    return 1  #129 (line in Coconut source)


# Finding positions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token_length)  #128 (line in Coconut source)


class _Source(_coconut.NamedTuple("_Source", [("inp", 'T.Any'), ("base", 'int'), ("offset", 'int'), ("pos", 'SourcePos'), ("tab_width", 'int'), ("prefix", 'str')])):  #135 (line in Coconut source)
    """
    A PosState whose input starts at the offset base rather than its own, so
    that moving on to later offsets doesn't copy the rest of the input.
    """  #146 (line in Coconut source)


    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('inp', 'base', 'offset', 'pos', 'tab_width', 'prefix')  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        inp: T.Any  #135 (line in Coconut source)
        base: int  #135 (line in Coconut source)
        offset: int  #135 (line in Coconut source)
        pos: SourcePos  #135 (line in Coconut source)
        tab_width: int  #135 (line in Coconut source)
        prefix: str  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inp, base, offset, pos, tab_width, prefix,) = _coconut.data_field_getters(6)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inp', 'base', 'offset', 'pos', 'tab_width', 'prefix'))  #135 (line in Coconut source)

def _source(pst: PosState) -> _Source:  #149 (line in Coconut source)
    return _Source(  #150 (line in Coconut source)
        pst.pstateInput,  #151 (line in Coconut source)
        pst.pstateOffset,  #152 (line in Coconut source)
        pst.pstateOffset,  #153 (line in Coconut source)
        pst.pstateSourcePos,  #154 (line in Coconut source)
        pst.pstateTabWidth,  #155 (line in Coconut source)
        pst.pstateLinePrefix)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_source)  #149 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _pos_state(src: _Source) -> PosState:  #160 (line in Coconut source)
    return _coconut_tail_call_of(PosState)(  #161 (line in Coconut source)
        src.inp[src.offset - src.base:], src.offset, src.pos, src.tab_width, src.prefix)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pos_state)  #160 (line in Coconut source)


if TYPE_CHECKING:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def _text(chunk: T.Any) -> Maybe[str]:  #166 (line in Coconut source)
        """Some of the input as a str, if it's text."""  #166 (line in Coconut source)

        if _coconut.isinstance(chunk, str):  #169 (line in Coconut source)
            _coconut_case_chunk_0 = chunk  #169 (line in Coconut source)
            return Just(_coconut_case_chunk_0)  #169 (line in Coconut source)
        if _coconut.isinstance(chunk, bytes):  #170 (line in Coconut source)
            _coconut_case_chunk_1 = chunk  #170 (line in Coconut source)
            return Just(_coconut_case_chunk_1.decode("latin-1"))  #170 (line in Coconut source)
        return nothing  #171 (line in Coconut source)


else:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    @_coconut_match_params('0 chunk', {"chunk": 'T.Any', "return": 'Maybe[str]'})  #166 (line in Coconut source)
    def _text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
        """Some of the input as a str, if it's text."""  #166 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #166 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #166 (line in Coconut source)
        if not _coconut_match_check_1:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("chunk" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("chunk")  #169 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, str):  #169 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_3  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #169 (line in Coconut source)

                return _coconut_tail_call_of(Just)(chunk)  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("chunk" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("chunk")  #170 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_4, bytes):  #170 (line in Coconut source)
                    _coconut_match_set_name_chunk = _coconut_match_temp_4  #170 (line in Coconut source)
                    if not _coconut_match_kwargs:  #170 (line in Coconut source)
                        _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                chunk = _coconut_match_set_name_chunk  #170 (line in Coconut source)

                return _coconut_tail_call_of(Just)(chunk.decode("latin-1"))  #170 (line in Coconut source)

        if not _coconut_match_check_1:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_1 = True  #171 (line in Coconut source)
            if _coconut_match_check_1:  #171 (line in Coconut source)

                return nothing  #171 (line in Coconut source)



        if _coconut_match_check_1 is False:  #166 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _text', _coconut_match_args, _coconut_match_kwargs)  #166 (line in Coconut source)




def _advance(tab_width: int, column: int, c: str) -> int:  #174 (line in Coconut source)
    return (column + tab_width - (column - 1) % tab_width  #175 (line in Coconut source)
        if c == "\t"  #176 (line in Coconut source)
        else column + charLength(c))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _move_to(offset: int, src: _Source) -> _Source:  #181 (line in Coconut source)
    """src at a later offset."""  #182 (line in Coconut source)
    _coconut_case_match_to_0 = _text(src.inp[src.offset - src.base:offset - src.base])  #183 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #184 (line in Coconut source)
    if TYPE_CHECKING:  #184 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #184 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #184 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #184 (line in Coconut source)
            _coconut_case_match_check_0 = True  #184 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #184 (line in Coconut source)
        return _coconut_tail_call_of(src._replace)(  #185 (line in Coconut source)
            offset=max(offset, src.offset), pos=_token_pos(offset, src), prefix="")  #186 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #188 (line in Coconut source)
        if TYPE_CHECKING:  #188 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #188 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #188 (line in Coconut source)
            text = _coconut_sentinel  #188 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #188 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #188 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_6[0]  #188 (line in Coconut source)
                _coconut_case_match_check_0 = True  #188 (line in Coconut source)
        if _coconut_case_match_check_0:  #188 (line in Coconut source)
            text = _coconut_match_set_name_text  #188 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #188 (line in Coconut source)
            newlines = text.count("\n")  #189 (line in Coconut source)
            last_line = text[text.rfind("\n") + 1:]  #190 (line in Coconut source)
            start = pos1 if newlines else src.pos.sourceColumn  #191 (line in Coconut source)
            return _coconut_tail_call_of(src._replace)(  #192 (line in Coconut source)
                offset=max(offset, src.offset),  #193 (line in Coconut source)
                pos=SourcePos(  #194 (line in Coconut source)
                    src.pos.sourceName,  #195 (line in Coconut source)
                    src.pos.sourceLine + newlines,  #196 (line in Coconut source)
                    start + len(last_line)  #197 (line in Coconut source)
                    if last_line.isascii() and last_line.isprintable()  #198 (line in Coconut source)
                    else reduce(_coconut_partial(_advance, src.tab_width), last_line, start)),  #199 (line in Coconut source)
                prefix=last_line if newlines else src.prefix + last_line)  #201 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #183 (line in Coconut source)
        if TYPE_CHECKING:  #183 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #183 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #183 (line in Coconut source)
                _coconut.match_already_handled()  #183 (line in Coconut source)
            else:  #183 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #183 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #183 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_move_to)  #181 (line in Coconut source)


def _moves(offsets: _coconut.typing.Iterable[int], src: _Source) -> T.List[_Source]:  #205 (line in Coconut source)
    """src at each of some increasing offsets."""  #206 (line in Coconut source)
    return list(scan(lambda acc, offset: _move_to(offset, acc), T.cast(T.Any, offsets), src))[1:]  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moves)  #205 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def _token_pos(offset: int, src: _Source) -> SourcePos:  #210 (line in Coconut source)
    """The position of the token at offset (or at the end, of the last one)."""  #211 (line in Coconut source)
    at = min(offset - src.base, len(src.inp) - 1)  #212 (line in Coconut source)
    tok = src.inp[at] if at >= 0 else None  #213 (line in Coconut source)
    if at < offset - src.base and (defines)(tok, "__endPos__"):  #214 (line in Coconut source)
        return _coconut_tail_call_of(method(tok, "__endPos__"))()  #215 (line in Coconut source)
    if (defines)(tok, "__sourcePos__"):  #216 (line in Coconut source)
        return _coconut_tail_call_of(method(tok, "__sourcePos__"))()  #217 (line in Coconut source)
    return _coconut_tail_call_of(src.pos._replace)(  #218 (line in Coconut source)
        sourceColumn=src.pos.sourceColumn + max(offset - src.offset, 0))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token_pos)  #210 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def _line_at(src: _Source) -> Maybe[str]:  #223 (line in Coconut source)
    """The whole line that src is on, if the input is text or knows its lines."""  #224 (line in Coconut source)
    if (defines)(src.inp, "__sourceLine__"):  #225 (line in Coconut source)
        return _coconut_tail_call_of(method(src.inp, "__sourceLine__"))(src.pos.sourceLine)  #226 (line in Coconut source)
    start = src.offset - src.base  #227 (line in Coconut source)
    _coconut_case_match_to_1 = _text(src.inp[start:_line_end(src.inp, start)])  #228 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #229 (line in Coconut source)
    if TYPE_CHECKING:  #229 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #229 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #229 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #229 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #229 (line in Coconut source)
            _coconut_case_match_check_1 = True  #229 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #229 (line in Coconut source)
        return nothing  #230 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #231 (line in Coconut source)
        if TYPE_CHECKING:  #231 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #231 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #231 (line in Coconut source)
            rest = _coconut_sentinel  #231 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #231 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #231 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_8[0]  #231 (line in Coconut source)
                _coconut_case_match_check_1 = True  #231 (line in Coconut source)
        if _coconut_case_match_check_1:  #231 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #231 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #231 (line in Coconut source)
            return _coconut_tail_call_of(Just)(_expand_tabs(src.tab_width, src.prefix + rest) or "<empty line>")  #232 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #228 (line in Coconut source)
        if TYPE_CHECKING:  #228 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #228 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #228 (line in Coconut source)
                _coconut.match_already_handled()  #228 (line in Coconut source)
            else:  #228 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #228 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #228 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_at)  #223 (line in Coconut source)


if TYPE_CHECKING:  #235 (line in Coconut source)
    def _line_end(inp: T.Any, start: int) -> int:  #235 (line in Coconut source)

        if _coconut.isinstance(inp, str):  #237 (line in Coconut source)
            _coconut_case_inp_0 = inp  #238 (line in Coconut source)
            return ((lambda end: end if end >= 0 else len(_coconut_case_inp_0))(_coconut_case_inp_0.find("\n", start)))  #238 (line in Coconut source)
        if _coconut.isinstance(inp, bytes):  #240 (line in Coconut source)
            _coconut_case_inp_1 = inp  #241 (line in Coconut source)
            return ((lambda end: end if end >= 0 else len(_coconut_case_inp_1))(_coconut_case_inp_1.find(b"\n", start)))  #241 (line in Coconut source)
        return start  #243 (line in Coconut source)


else:  #235 (line in Coconut source)
    @_coconut_match_params('0 inp, start', {"inp": 'T.Any', "start": 'int', "return": 'int'})  #235 (line in Coconut source)
    def _line_end(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #235 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #235 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #235 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #235 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #235 (line in Coconut source)
        if not _coconut_match_check_2:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #237 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("inp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("inp")  #237 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #237 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_9, str):  #237 (line in Coconut source)
                    _coconut_match_set_name_inp = _coconut_match_temp_9  #237 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_10  #237 (line in Coconut source)
                    if not _coconut_match_kwargs:  #237 (line in Coconut source)
                        _coconut_match_check_2 = True  #237 (line in Coconut source)
            if _coconut_match_check_2:  #237 (line in Coconut source)
                inp = _coconut_match_set_name_inp  #237 (line in Coconut source)
                start = _coconut_match_set_name_start  #237 (line in Coconut source)

                return ((lambda end: end if end >= 0 else len(inp))(inp.find("\n", start)))  #238 (line in Coconut source)

        if not _coconut_match_check_2:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("inp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("inp")  #240 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #240 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_11, bytes):  #240 (line in Coconut source)
                    _coconut_match_set_name_inp = _coconut_match_temp_11  #240 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_12  #240 (line in Coconut source)
                    if not _coconut_match_kwargs:  #240 (line in Coconut source)
                        _coconut_match_check_2 = True  #240 (line in Coconut source)
            if _coconut_match_check_2:  #240 (line in Coconut source)
                inp = _coconut_match_set_name_inp  #240 (line in Coconut source)
                start = _coconut_match_set_name_start  #240 (line in Coconut source)

                return ((lambda end: end if end >= 0 else len(inp))(inp.find(b"\n", start)))  #241 (line in Coconut source)

        if not _coconut_match_check_2:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #243 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_13  #243 (line in Coconut source)
                if not _coconut_match_kwargs:  #243 (line in Coconut source)
                    _coconut_match_check_2 = True  #243 (line in Coconut source)
            if _coconut_match_check_2:  #243 (line in Coconut source)
                start = _coconut_match_set_name_start  #243 (line in Coconut source)

                return start  #243 (line in Coconut source)



        if _coconut_match_check_2 is False:  #235 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _line_end', _coconut_match_args, _coconut_match_kwargs)  #235 (line in Coconut source)




def _expand_tabs(tab_width: int, s: str) -> str:  #246 (line in Coconut source)
    return reduce(  #247 (line in Coconut source)
        lambda line, piece: line + " " * (  #248 (line in Coconut source)
            tab_width - stringLength(line) % tab_width  #249 (line in Coconut source)
        ) + piece,  #250 (line in Coconut source)
        s.split("\t"))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand_tabs)  #246 (line in Coconut source)


def reachOffset(offset: int, pst: PosState) -> (_coconut.typing.Tuple[Maybe[str], PosState]):  #255 (line in Coconut source)
    """
    reachOffset :: TraversableStream s => Int -> PosState s -> (Maybe String, PosState s)
    -- the state at a later offset, and the line that it's on (if the input
    --  is text), with tabs expanded
    """  #260 (line in Coconut source)
    _coconut_where_src_0 = _move_to(offset, _source(pst))  #262 (line in Coconut source)


    return (_line_at(_coconut_where_src_0), _pos_state(_coconut_where_src_0))  #261 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachOffset)  #255 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def reachOffsetNoLine(offset: int, pst: PosState) -> PosState:  #265 (line in Coconut source)
    """
    reachOffsetNoLine :: TraversableStream s => Int -> PosState s -> PosState s
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(_pos_state)(_move_to(offset, _source(pst)))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reachOffsetNoLine)  #265 (line in Coconut source)


__all__ = [  #272 (line in Coconut source)
    "take1_",  #273 (line in Coconut source)
    "takeN_",  #274 (line in Coconut source)
    "takeWhile_",  #275 (line in Coconut source)
    "showTokens",  #276 (line in Coconut source)
    "tokensLength",  #277 (line in Coconut source)
    "reachOffset",  #278 (line in Coconut source)
    "reachOffsetNoLine"]  #279 (line in Coconut source)
