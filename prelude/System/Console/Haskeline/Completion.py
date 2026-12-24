#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8d162e85

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../../prelude-source/System/Console/Haskeline/Completion.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Haskeline.Completion: functions that complete what's to the
left of the cursor, when tab is pressed.

A completion function gets the parts of the line that are to the left of
the cursor, *reversed*, and to the right of it. It returns what's left of
the left part, still reversed, once the word that's being completed is taken
off of it, and the ways to complete the word:

    commands = ["help", "history", "quit"]
    completeCommand = completeWord(Nothing(), " ", word => pure(
        [simpleCompletion(command) for command in commands if command.startswith(word)]
    ))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



import os as _os  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import liftIO  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.deriving import deriving  #20 (line in Coconut source)
from prelude.base.deriving import Ord  #20 (line in Coconut source)
from prelude.base.deriving import Read  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.System.FilePath import addTrailingPathSeparator  #23 (line in Coconut source)
from prelude.System.FilePath import isPathSeparator  #23 (line in Coconut source)
from prelude.System.FilePath import replaceFileName  #23 (line in Coconut source)
from prelude.System.FilePath import splitFileName  #23 (line in Coconut source)


@deriving(Ord, Read)  #31 (line in Coconut source)
class Completion(_coconut.typing.NamedTuple("Completion", [("replacement", 'str'), ("display", 'str'), ("isFinished", 'bool')])):  #32 (line in Coconut source)
    """
    data Completion = Completion {replacement, display :: String, isFinished :: Bool} deriving (Eq, Ord, Show)
    -- what to put in the line, what to show in a list of completions, and
    --  whether to put a space after it (or a quote, if there's one before it)
    """  #37 (line in Coconut source)


# (T.Any is M Completion[] or M (str; Completion[]), for a monad M)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('replacement', 'display', 'isFinished')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        replacement: str  #32 (line in Coconut source)
        display: str  #32 (line in Coconut source)
        isFinished: bool  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (replacement, display, isFinished,) = _coconut.data_field_getters(3)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    def __new__(cls, replacement: str, display: str, isFinished: bool=True):  #32 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (replacement, display, isFinished))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #32 (line in Coconut source)
        _field_defaults = {"isFinished": __new__.__defaults__[0]}  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('replacement', 'display', 'isFinished'))  #32 (line in Coconut source)

if TYPE_CHECKING:  #41 (line in Coconut source)
    CompletionFunc = _coconut.TypeAliasType("CompletionFunc", '_coconut.typing.Callable[[(_coconut.typing.Tuple[str, str])], T.Any]')  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    CompletionFunc = _coconut_type_alias('CompletionFunc', '_coconut.typing.Callable[[(_coconut.typing.Tuple[str, str])], T.Any]', _coconut.globals())  #41 (line in Coconut source)



@_coconut_tco  #44 (line in Coconut source)
def simpleCompletion(text: str) -> Completion:  #44 (line in Coconut source)
    """
    simpleCompletion :: String -> Completion
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(Completion)(text, text)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleCompletion)  #44 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def noCompletion(line: (_coconut.typing.Tuple[str, str])) -> T.Any:  #51 (line in Coconut source)
    """
    noCompletion :: Monad m => CompletionFunc m
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(pure)((line[0], []))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noCompletion)  #51 (line in Coconut source)


def fallbackCompletion(first: CompletionFunc, second: CompletionFunc) -> CompletionFunc:  #58 (line in Coconut source)
    """
    fallbackCompletion :: Monad m => CompletionFunc m -> CompletionFunc m -> CompletionFunc m
    -- what second gives, if first gives nothing
    """  #62 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            line = _coconut.typing.cast(_coconut.typing.Any, None)  #63 (line in Coconut source)
        else:  #63 (line in Coconut source)
            try: line = _coconut_lambda_locals_0['line'] if 'line' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #63 (line in Coconut source)
            except _coconut.NameError: pass  #63 (line in Coconut source)
        @_coconut_tco  #63 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #63 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
            _coconut_match_check_0 = False  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #63 (line in Coconut source)
                rest = _coconut_sentinel  #63 (line in Coconut source)
                found = _coconut_sentinel  #63 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #63 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #63 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_0[0]  #63 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_0[1]  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #63 (line in Coconut source)
                found = _coconut_match_set_name_found  #63 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #63 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'line => first(line) `bind` (def ((rest, found)) => pure((rest, found)) if found else second(line))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)
            if _coconut_match_check_0 is False:  #63 (line in Coconut source)
                raise _coconut_FunctionMatchError('line => first(line) `bind` (def ((rest, found)) => pure((rest, found)) if found else second(line))', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)
            if found:  #63 (line in Coconut source)
                return _coconut_tail_call_of(pure)((rest, found))  #63 (line in Coconut source)
            return _coconut_tail_call_of(second)(line)  #63 (line in Coconut source)

        return _coconut_lambda_0  #63 (line in Coconut source)
    return lambda line: (bind)(first(line), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: line, )))))  #63 (line in Coconut source)


# Words:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fallbackCompletion)  #58 (line in Coconut source)


if TYPE_CHECKING:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def _escaped_break(esc: Maybe[str], is_space: _coconut.typing.Callable[[str], bool], line: str, found: str=_coconut.typing.cast(_coconut.typing.Any, ...)) -> (_coconut.typing.Tuple[str, str]):  #69 (line in Coconut source)
        """The word that the reversed line starts with, still reversed, without its escapes, and the rest of the line."""  #69 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        if _coconut.isinstance(esc, Just):  #73 (line in Coconut source)
            e = _coconut.fields_of(Just)(esc)[0]  #73 (line in Coconut source)
            if line[1:2] == e and (line[0] == e or is_space(line[0])):  #76 (line in Coconut source)
                return _escaped_break(Just(e), is_space, line[2:], found + line[0])  #78 (line in Coconut source)
        if line and not is_space(line[0]):  #79 (line in Coconut source)
            return _escaped_break(esc, is_space, line[1:], found + line[0])  #80 (line in Coconut source)
        return (found, line)  #81 (line in Coconut source)


else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('0 esc, is_space, line, found=""', {"esc": 'Maybe[str]', "is_space": '_coconut.typing.Callable[[str], bool]', "line": 'str', "found": 'str', "return": '(_coconut.typing.Tuple[str, str])'})  #70 (line in Coconut source)
    def _escaped_break(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """The word that the reversed line starts with, still reversed, without its escapes, and the rest of the line."""  #69 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #69 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #69 (line in Coconut source)
        while True:  #69 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #69 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #69 (line in Coconut source)
            if not _coconut_match_check_1:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("is_space" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("line" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 3 and "found" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #72 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("is_space")  #72 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("line")  #72 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found") if "found" in _coconut_match_kwargs else _coconut_sentinel  #72 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Just):  #72 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                        _coconut_match_set_name_is_space = _coconut_match_temp_2  #72 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_3  #72 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #72 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_5[0]  #72 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_sentinel:  #72 (line in Coconut source)
                                _coconut_match_temp_4 = ""  #72 (line in Coconut source)
                            _coconut_match_set_name_found = _coconut_match_temp_4  #72 (line in Coconut source)
                            if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                _coconut_match_check_1 = True  #72 (line in Coconut source)
                if _coconut_match_check_1:  #72 (line in Coconut source)
                    e = _coconut_match_set_name_e  #72 (line in Coconut source)
                    is_space = _coconut_match_set_name_is_space  #72 (line in Coconut source)
                    line = _coconut_match_set_name_line  #72 (line in Coconut source)
                    found = _coconut_match_set_name_found  #72 (line in Coconut source)
                    if line[1:2] == e and (line[0] == e or is_space(line[0])):  #76 (line in Coconut source)

                        try:  #78 (line in Coconut source)
                            _coconut_tre_check_0 = _escaped_break is _coconut_recursive_func_0  #78 (line in Coconut source)
                        except _coconut.NameError:  #78 (line in Coconut source)
                            _coconut_tre_check_0 = False  #78 (line in Coconut source)
                        if _coconut_tre_check_0:  #78 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(Just(e), is_space, line[2:], found + line[0])  #78 (line in Coconut source)
                            continue  #78 (line in Coconut source)
                        else:  #78 (line in Coconut source)
                            return _coconut_tail_call_of(_escaped_break)(Just(e), is_space, line[2:], found + line[0])  #78 (line in Coconut source)

                    else:  #76 (line in Coconut source)
                        _coconut_match_check_1 = False  #72 (line in Coconut source)

            if not _coconut_match_check_1:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("esc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("is_space" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("line" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 3 and "found" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("esc")  #79 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("is_space")  #79 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("line")  #79 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found") if "found" in _coconut_match_kwargs else _coconut_sentinel  #79 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_6  #79 (line in Coconut source)
                    _coconut_match_set_name_is_space = _coconut_match_temp_7  #79 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_8  #79 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_match_temp_9 is _coconut_sentinel:  #79 (line in Coconut source)
                        _coconut_match_temp_9 = ""  #79 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_9  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_1 = True  #79 (line in Coconut source)
                if _coconut_match_check_1:  #79 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #79 (line in Coconut source)
                    is_space = _coconut_match_set_name_is_space  #79 (line in Coconut source)
                    line = _coconut_match_set_name_line  #79 (line in Coconut source)
                    found = _coconut_match_set_name_found  #79 (line in Coconut source)
                    if line and not is_space(line[0]):  #79 (line in Coconut source)

                        try:  #80 (line in Coconut source)
                            _coconut_tre_check_0 = _escaped_break is _coconut_recursive_func_0  #80 (line in Coconut source)
                        except _coconut.NameError:  #80 (line in Coconut source)
                            _coconut_tre_check_0 = False  #80 (line in Coconut source)
                        if _coconut_tre_check_0:  #80 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(esc, is_space, line[1:], found + line[0])  #80 (line in Coconut source)
                            continue  #80 (line in Coconut source)
                        else:  #80 (line in Coconut source)
                            return _coconut_tail_call_of(_escaped_break)(esc, is_space, line[1:], found + line[0])  #80 (line in Coconut source)

                    else:  #79 (line in Coconut source)
                        _coconut_match_check_1 = False  #79 (line in Coconut source)

            if not _coconut_match_check_1:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("line" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 3 and "found" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("line")  #81 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found") if "found" in _coconut_match_kwargs else _coconut_sentinel  #81 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_10  #81 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_match_temp_11 is _coconut_sentinel:  #81 (line in Coconut source)
                        _coconut_match_temp_11 = ""  #81 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_11  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_1 = True  #81 (line in Coconut source)
                if _coconut_match_check_1:  #81 (line in Coconut source)
                    line = _coconut_match_set_name_line  #81 (line in Coconut source)
                    found = _coconut_match_set_name_found  #81 (line in Coconut source)

                    return (found, line)  #81 (line in Coconut source)



            if _coconut_match_check_1 is False:  #69 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _escaped_break:', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
            return None  #69 (line in Coconut source)

    _coconut_recursive_func_0 = _escaped_break  #69 (line in Coconut source)



if TYPE_CHECKING:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def _escape(esc: Maybe[str], is_special: _coconut.typing.Callable[[str], bool], completion: Completion) -> Completion:  #84 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        if _coconut.isinstance(esc, Just):  #86 (line in Coconut source)
            e = _coconut.fields_of(Just)(esc)[0]  #86 (line in Coconut source)
            return completion._replace(  #86 (line in Coconut source)
                replacement="".join(  #87 (line in Coconut source)
                    (e + c if c == e or is_special(c) else c for c in completion.replacement)))  #88 (line in Coconut source)
        return completion  #91 (line in Coconut source)


else:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_match_params('1 esc, is_special, completion', {"esc": 'Maybe[str]', "is_special": '_coconut.typing.Callable[[str], bool]', "completion": 'Completion', "return": 'Completion'})  #85 (line in Coconut source)
    def _escape(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #84 (line in Coconut source)
        if not _coconut_match_check_2:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("is_special" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("completion" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("is_special")  #86 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("completion")  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Just):  #86 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    _coconut_match_set_name_is_special = _coconut_match_temp_13  #86 (line in Coconut source)
                    _coconut_match_set_name_completion = _coconut_match_temp_14  #86 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_15[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_2 = True  #86 (line in Coconut source)
            if _coconut_match_check_2:  #86 (line in Coconut source)
                e = _coconut_match_set_name_e  #86 (line in Coconut source)
                is_special = _coconut_match_set_name_is_special  #86 (line in Coconut source)
                completion = _coconut_match_set_name_completion  #86 (line in Coconut source)

                return _coconut_tail_call_of(completion._replace)(  #86 (line in Coconut source)
                    replacement="".join(  #87 (line in Coconut source)
                        (e + c if c == e or is_special(c) else c for c in completion.replacement)))  #88 (line in Coconut source)

        if not _coconut_match_check_2:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("completion" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("completion")  #91 (line in Coconut source)
                _coconut_match_set_name_completion = _coconut_match_temp_16  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_2 = True  #91 (line in Coconut source)
            if _coconut_match_check_2:  #91 (line in Coconut source)
                completion = _coconut_match_set_name_completion  #91 (line in Coconut source)

                return completion  #91 (line in Coconut source)



        if _coconut_match_check_2 is False:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _escape:', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)




def completeWordWithPrev_(  #94 (line in Coconut source)
    esc: Maybe[str],  #95 (line in Coconut source)
    isSpace: _coconut.typing.Callable[[str], bool],  #96 (line in Coconut source)
    func: _coconut.typing.Callable[[str, str], T.Any]  #97 (line in Coconut source)
    ) -> CompletionFunc:  #98 (line in Coconut source)
    """
    completeWordWithPrev' :: Monad m => Maybe Char -> (Char -> Bool) -> (String -> String -> m [Completion]) -> CompletionFunc m
    -- completeWord_, but func also gets what's before the word, reversed
    """  #102 (line in Coconut source)

    @_coconut_tco  #104 (line in Coconut source)
    def complete(line: (_coconut.typing.Tuple[str, str])) -> T.Any:  #104 (line in Coconut source)
        word, rest = _escaped_break(esc, isSpace, line[0])  #105 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #106 (line in Coconut source)
            lambda found: (rest, [_escape(esc, isSpace, x) for x in found]),  #107 (line in Coconut source)
            func(rest, word[::-1]))  #108 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(complete, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T})  #104 (line in Coconut source)


    return complete  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeWordWithPrev_)  #94 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def completeWordWithPrev(  #114 (line in Coconut source)
    esc: Maybe[str],  #115 (line in Coconut source)
    spaces: str,  #116 (line in Coconut source)
    func: _coconut.typing.Callable[[str, str], T.Any]  #117 (line in Coconut source)
    ) -> CompletionFunc:  #118 (line in Coconut source)
    """
    completeWordWithPrev :: Monad m => Maybe Char -> [Char] -> (String -> String -> m [Completion]) -> CompletionFunc m
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(completeWordWithPrev_)(esc, (_coconut_complex_partial(_coconut_in, {1: spaces}, 2, ())), func)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeWordWithPrev)  #114 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def completeWord_(  #125 (line in Coconut source)
    esc: Maybe[str],  #126 (line in Coconut source)
    isSpace: _coconut.typing.Callable[[str], bool],  #127 (line in Coconut source)
    func: _coconut.typing.Callable[[str], T.Any]  #128 (line in Coconut source)
    ) -> CompletionFunc:  #129 (line in Coconut source)
    """
    completeWord' :: Monad m => Maybe Char -> (Char -> Bool) -> (String -> m [Completion]) -> CompletionFunc m
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(completeWordWithPrev_)(esc, isSpace, lambda _, word: func(word))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeWord_)  #125 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def completeWord(esc: Maybe[str], spaces: str, func: _coconut.typing.Callable[[str], T.Any]) -> CompletionFunc:  #136 (line in Coconut source)
    """
    completeWord :: Monad m => Maybe Char -> [Char] -> (String -> m [Completion]) -> CompletionFunc m
    -- complete the word before the cursor with func; words are separated by
    --  the characters in spaces, unless they come after the escape character
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(completeWord_)(esc, (_coconut_complex_partial(_coconut_in, {1: spaces}, 2, ())), func)  #142 (line in Coconut source)


# Quoted words:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeWord)  #136 (line in Coconut source)


if TYPE_CHECKING:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def _split_at_quote(esc: Maybe[str], quotes: str, line: str, found: str=_coconut.typing.cast(_coconut.typing.Any, ...)) -> Maybe[(_coconut.typing.Tuple[str, str])]:  #148 (line in Coconut source)
        """What's after the last quote (which the reversed line has first), and what's before it."""  #148 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        if _coconut.isinstance(esc, Just):  #151 (line in Coconut source)
            e = _coconut.fields_of(Just)(esc)[0]  #151 (line in Coconut source)
            if line[1:2] == e and line[0] in quotes + e:  #151 (line in Coconut source)
                return _split_at_quote(Just(e), quotes, line[2:], found + line[0])  #152 (line in Coconut source)
        if line == "":  #153 (line in Coconut source)
            return Nothing()  #153 (line in Coconut source)
        return (  #155 (line in Coconut source)
            Just((found, line[1:]))  #156 (line in Coconut source)
            if line[0] in quotes  #157 (line in Coconut source)
            else _split_at_quote(esc, quotes, line[1:], found + line[0]))  #158 (line in Coconut source)


else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_match_params('0 esc, quotes, line, found=""', {"esc": 'Maybe[str]', "quotes": 'str', "line": 'str', "found": 'str', "return": 'Maybe[(_coconut.typing.Tuple[str, str])]'})  #149 (line in Coconut source)
    def _split_at_quote(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """What's after the last quote (which the reversed line has first), and what's before it."""  #148 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #148 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #148 (line in Coconut source)
        while True:  #148 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #148 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #148 (line in Coconut source)
            if not _coconut_match_check_3:  #151 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("quotes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("line" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 3 and "found" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #151 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("quotes")  #151 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("line")  #151 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found") if "found" in _coconut_match_kwargs else _coconut_sentinel  #151 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Just):  #151 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
                        _coconut_match_set_name_quotes = _coconut_match_temp_18  #151 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_19  #151 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #151 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_21[0]  #151 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_match_temp_20 is _coconut_sentinel:  #151 (line in Coconut source)
                                _coconut_match_temp_20 = ""  #151 (line in Coconut source)
                            _coconut_match_set_name_found = _coconut_match_temp_20  #151 (line in Coconut source)
                            if not _coconut_match_kwargs:  #151 (line in Coconut source)
                                _coconut_match_check_3 = True  #151 (line in Coconut source)
                if _coconut_match_check_3:  #151 (line in Coconut source)
                    e = _coconut_match_set_name_e  #151 (line in Coconut source)
                    quotes = _coconut_match_set_name_quotes  #151 (line in Coconut source)
                    line = _coconut_match_set_name_line  #151 (line in Coconut source)
                    found = _coconut_match_set_name_found  #151 (line in Coconut source)
                    if line[1:2] == e and line[0] in quotes + e:  #151 (line in Coconut source)

                        try:  #152 (line in Coconut source)
                            _coconut_tre_check_0 = _split_at_quote is _coconut_recursive_func_1  #152 (line in Coconut source)
                        except _coconut.NameError:  #152 (line in Coconut source)
                            _coconut_tre_check_0 = False  #152 (line in Coconut source)
                        if _coconut_tre_check_0:  #152 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(Just(e), quotes, line[2:], found + line[0])  #152 (line in Coconut source)
                            continue  #152 (line in Coconut source)
                        else:  #152 (line in Coconut source)
                            return _coconut_tail_call_of(_split_at_quote)(Just(e), quotes, line[2:], found + line[0])  #152 (line in Coconut source)

                    else:  #151 (line in Coconut source)
                        _coconut_match_check_3 = False  #151 (line in Coconut source)

            if not _coconut_match_check_3:  #153 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and (not (_coconut_match_args_len > 3 and "found" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                    if _coconut_match_args[2] == "":  #153 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found") if "found" in _coconut_match_kwargs else _coconut_sentinel  #153 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_22 is _coconut_sentinel:  #153 (line in Coconut source)
                            _coconut_match_temp_22 = ""  #153 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_22  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_3 = True  #153 (line in Coconut source)
                if _coconut_match_check_3:  #153 (line in Coconut source)
                    found = _coconut_match_set_name_found  #153 (line in Coconut source)

                    return _coconut_tail_call_of(Nothing)()  #153 (line in Coconut source)

            if not _coconut_match_check_3:  #154 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("esc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("quotes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("line" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 3 and "found" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("esc")  #154 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("quotes")  #154 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("line")  #154 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found") if "found" in _coconut_match_kwargs else _coconut_sentinel  #154 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_23  #154 (line in Coconut source)
                    _coconut_match_set_name_quotes = _coconut_match_temp_24  #154 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_25  #154 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_match_temp_26 is _coconut_sentinel:  #154 (line in Coconut source)
                        _coconut_match_temp_26 = ""  #154 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_26  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_3 = True  #154 (line in Coconut source)
                if _coconut_match_check_3:  #154 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #154 (line in Coconut source)
                    quotes = _coconut_match_set_name_quotes  #154 (line in Coconut source)
                    line = _coconut_match_set_name_line  #154 (line in Coconut source)
                    found = _coconut_match_set_name_found  #154 (line in Coconut source)

                    if line[0] in quotes:  #157 (line in Coconut source)
                        return _coconut_tail_call_of(Just)((found, line[1:]))  #156 (line in Coconut source)
                    try:  #158 (line in Coconut source)
                        _coconut_tre_check_0 = _split_at_quote is _coconut_recursive_func_1  #158 (line in Coconut source)
                    except _coconut.NameError:  #158 (line in Coconut source)
                        _coconut_tre_check_0 = False  #158 (line in Coconut source)
                    if _coconut_tre_check_0:  #158 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(esc, quotes, line[1:], found + line[0])  #155 (line in Coconut source)
                        continue  #155 (line in Coconut source)
                    else:  #158 (line in Coconut source)
                        return _coconut_tail_call_of(_split_at_quote)(esc, quotes, line[1:], found + line[0])  #158 (line in Coconut source)




            if _coconut_match_check_3 is False:  #148 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _split_at_quote:', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)
            return None  #148 (line in Coconut source)

    _coconut_recursive_func_1 = _split_at_quote  #148 (line in Coconut source)



def _is_unquoted(esc: Maybe[str], quotes: str, line: str) -> bool:  #162 (line in Coconut source)
    _coconut_case_match_to_0 = _split_at_quote(esc, quotes, line)  #163 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #164 (line in Coconut source)
    if TYPE_CHECKING:  #164 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #164 (line in Coconut source)
        rest = _coconut_sentinel  #164 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #164 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #164 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_temp_27[0]  #164 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 2):  #164 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_28[1]  #164 (line in Coconut source)
                _coconut_case_match_check_0 = True  #164 (line in Coconut source)
    if _coconut_case_match_check_0:  #164 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #164 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #164 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((_, rest)) = not _is_unquoted(esc, quotes, rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #164 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #164 (line in Coconut source)
        return not _is_unquoted(esc, quotes, rest)  #164 (line in Coconut source)
    return True  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_unquoted)  #162 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _add_quotes(completion: Completion) -> Completion:  #168 (line in Coconut source)
    return _coconut_tail_call_of(completion._replace)(  #169 (line in Coconut source)
        replacement='"' + completion.replacement + ('"' if completion.isFinished else ""))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_quotes)  #168 (line in Coconut source)


def completeQuotedWord(  #174 (line in Coconut source)
    esc: Maybe[str],  #175 (line in Coconut source)
    quotes: str,  #176 (line in Coconut source)
    func: _coconut.typing.Callable[[str], T.Any],  #177 (line in Coconut source)
    alternative: CompletionFunc  #178 (line in Coconut source)
    ) -> CompletionFunc:  #179 (line in Coconut source)
    """
    completeQuotedWord :: Monad m => Maybe Char -> [Char] -> (String -> m [Completion]) -> CompletionFunc m -> CompletionFunc m
    -- complete what's after an open quote with func, or, if there isn't
    --  one, use alternative
    """  #184 (line in Coconut source)

    if TYPE_CHECKING:  #186 (line in Coconut source)
        @_coconut_tco  #186 (line in Coconut source)
        def complete(line: (_coconut.typing.Tuple[str, str]), split: Maybe[(_coconut.typing.Tuple[str, str])]) -> T.Any:  #186 (line in Coconut source)

            _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
            if _coconut.isinstance(split, Just) and _coconut.bool():  #188 (line in Coconut source)
                _coconut_case_item_0 = _coconut.fields_of(Just)(split)[0]  #188 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #188 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_0) == 2  #188 (line in Coconut source)
                word = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #188 (line in Coconut source)
                rest = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #188 (line in Coconut source)
                if _is_unquoted(esc, quotes, rest):  #188 (line in Coconut source)
                    return fmap(  #188 (line in Coconut source)
                        lambda found: (  #189 (line in Coconut source)
                            rest, [_add_quotes(_escape(esc, (_coconut_complex_partial(_coconut_in, {1: quotes}, 2, ())), x)) for x in found]),  #190 (line in Coconut source)
                        func(word[::-1]))  #192 (line in Coconut source)
            return alternative(line)  #194 (line in Coconut source)

    else:  #186 (line in Coconut source)
        @_coconut_tco  #186 (line in Coconut source)
        @_coconut_match_params('2 line, split', {"line": '(_coconut.typing.Tuple[str, str])', "split": 'Maybe[(_coconut.typing.Tuple[str, str])]', "return": 'T.Any'}, closure={"_coconut": lambda: _coconut, "str": lambda: str, "Maybe": lambda: Maybe, "T": lambda: T})  #187 (line in Coconut source)
        def complete(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #186 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
            if not _coconut_match_check_4:  #188 (line in Coconut source)
                if _coconut_match_args_len == 2:  #188 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1]  #188 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, Just):  #188 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #188 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_temp_30[0]  #188 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2):  #188 (line in Coconut source)
                                _coconut_match_set_name_word = _coconut_match_temp_31[0]  #188 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_31[1]  #188 (line in Coconut source)
                                if not _coconut_match_kwargs:  #188 (line in Coconut source)
                                    _coconut_match_check_4 = True  #188 (line in Coconut source)
                if _coconut_match_check_4:  #188 (line in Coconut source)
                    word = _coconut_match_set_name_word  #188 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #188 (line in Coconut source)
                    if _is_unquoted(esc, quotes, rest):  #188 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #188 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def complete:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #188 (line in Coconut source)

                        return _coconut_tail_call_of(fmap)(  #188 (line in Coconut source)
                            lambda found: (  #189 (line in Coconut source)
                                rest, [_add_quotes(_escape(esc, (_coconut_complex_partial(_coconut_in, {1: quotes}, 2, ())), x)) for x in found]),  #190 (line in Coconut source)
                            func(word[::-1]))  #192 (line in Coconut source)
                    else:  #188 (line in Coconut source)
                        _coconut_match_check_4 = False  #188 (line in Coconut source)

            if not _coconut_match_check_4:  #194 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("line" not in _coconut_match_kwargs):  #194 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_args[0]  #194 (line in Coconut source)
                    if not _coconut_match_kwargs:  #194 (line in Coconut source)
                        _coconut_match_check_4 = True  #194 (line in Coconut source)
                if _coconut_match_check_4:  #194 (line in Coconut source)
                    line = _coconut_match_set_name_line  #194 (line in Coconut source)

                    return _coconut_tail_call_of(alternative)(line)  #194 (line in Coconut source)


            if _coconut_match_check_4 is False:  #186 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def complete:', _coconut_match_args, _coconut_match_kwargs)  #186 (line in Coconut source)




    return lambda line: complete(line, _split_at_quote(esc, quotes, line[0]))  #196 (line in Coconut source)


# File names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeQuotedWord)  #174 (line in Coconut source)


if TYPE_CHECKING:  #202 (line in Coconut source)
    def _fixed(directory: str) -> str:  #202 (line in Coconut source)

        if directory == "":  #204 (line in Coconut source)
            return "."  #204 (line in Coconut source)
        _coconut_case_item_1 = directory  #205 (line in Coconut source)
        if _coconut.bool():  #206 (line in Coconut source)
            rest = _coconut_sentinel  #205 (line in Coconut source)
            if rest and isPathSeparator(rest[0]):  #206 (line in Coconut source)
                return _os.path.expanduser("~") + rest  #207 (line in Coconut source)
        return directory  #208 (line in Coconut source)


else:  #202 (line in Coconut source)
    @_coconut_match_params('0 directory', {"directory": 'str', "return": 'str'})  #202 (line in Coconut source)
    def _fixed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #202 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #202 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #202 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #202 (line in Coconut source)
        if not _coconut_match_check_5:  #204 (line in Coconut source)
            if _coconut_match_args_len == 1:  #204 (line in Coconut source)
                if _coconut_match_args[0] == "":  #204 (line in Coconut source)
                    if not _coconut_match_kwargs:  #204 (line in Coconut source)
                        _coconut_match_check_5 = True  #204 (line in Coconut source)
            if _coconut_match_check_5:  #204 (line in Coconut source)

                return "."  #204 (line in Coconut source)

        if not _coconut_match_check_5:  #205 (line in Coconut source)
            if _coconut_match_args_len == 1:  #205 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("~")):  #205 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0][1:]  #205 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_32  #205 (line in Coconut source)
                    if not _coconut_match_kwargs:  #205 (line in Coconut source)
                        _coconut_match_check_5 = True  #205 (line in Coconut source)
            if _coconut_match_check_5:  #205 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #205 (line in Coconut source)
                if rest and isPathSeparator(rest[0]):  #206 (line in Coconut source)

                    return _os.path.expanduser("~") + rest  #207 (line in Coconut source)
                else:  #206 (line in Coconut source)
                    _coconut_match_check_5 = False  #205 (line in Coconut source)

        if not _coconut_match_check_5:  #208 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("directory" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("directory")  #208 (line in Coconut source)
                _coconut_match_set_name_directory = _coconut_match_temp_33  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_5 = True  #208 (line in Coconut source)
            if _coconut_match_check_5:  #208 (line in Coconut source)
                directory = _coconut_match_set_name_directory  #208 (line in Coconut source)

                return directory  #208 (line in Coconut source)



        if _coconut_match_check_5 is False:  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fixed:', _coconut_match_args, _coconut_match_kwargs)  #202 (line in Coconut source)




def _list_files(path: str) -> T.List[Completion]:  #211 (line in Coconut source)
    directory, start = splitFileName(path)  #212 (line in Coconut source)
    place = _fixed(directory)  #213 (line in Coconut source)
    return [  #214 (line in Coconut source)
        Completion(  #215 (line in Coconut source)
            addTrailingPathSeparator(full) if is_directory else full,  #216 (line in Coconut source)
            name,  #217 (line in Coconut source)
            not is_directory)  #218 (line in Coconut source)
        for name in sorted(_os.listdir(place) if _os.path.isdir(place) else [])  #220 (line in Coconut source)
        if name.startswith(start)  #221 (line in Coconut source)
        for full,  #222 (line in Coconut source)
        is_directory in [  #223 (line in Coconut source)
            (replaceFileName(path, name), _os.path.isdir(_os.path.join(place, name))),]]  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_files)  #211 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def listFiles(path: str) -> T.Any:  #229 (line in Coconut source)
    """
    listFiles :: MonadIO m => FilePath -> m [Completion]
    -- the files whose paths start with path
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(IO(lambda: _list_files(path)))  #234 (line in Coconut source)


#: filenameWordBreakChars :: String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(listFiles)  #229 (line in Coconut source)


filenameWordBreakChars = " \t\n`@$><=;|&{("  #238 (line in Coconut source)

#: completeFilename :: MonadIO m => CompletionFunc m
completeFilename: CompletionFunc = completeQuotedWord(  #241 (line in Coconut source)
    Just("\\"), "\"'", listFiles,  #242 (line in Coconut source)
    completeWord(Just("\\"), "\"'" + filenameWordBreakChars, listFiles))  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)


__all__ = [  #247 (line in Coconut source)
    "Completion",  #248 (line in Coconut source)
    "simpleCompletion",  #249 (line in Coconut source)
    "noCompletion",  #250 (line in Coconut source)
    "fallbackCompletion",  #251 (line in Coconut source)
    "completeWordWithPrev_",  #252 (line in Coconut source)
    "completeWordWithPrev",  #253 (line in Coconut source)
    "completeWord_",  #254 (line in Coconut source)
    "completeWord",  #255 (line in Coconut source)
    "completeQuotedWord",  #256 (line in Coconut source)
    "listFiles",  #257 (line in Coconut source)
    "filenameWordBreakChars",  #258 (line in Coconut source)
    "completeFilename",  #259 (line in Coconut source)
    "CompletionFunc"]  #260 (line in Coconut source)
