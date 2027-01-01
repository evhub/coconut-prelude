#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8a7e27d4

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import os as _os  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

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
class Completion(_coconut.NamedTuple("Completion", [("replacement", 'str'), ("display", 'str'), ("isFinished", 'bool')])):  #32 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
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
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #63 (line in Coconut source)
                rest = _coconut_sentinel  #63 (line in Coconut source)
                found = _coconut_sentinel  #63 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #63 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((rest, found))', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #63 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #63 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((rest, found))', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[0]  #63 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_0[1]  #63 (line in Coconut source)
            if _coconut_match_kwargs:  #63 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((rest, found))', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #63 (line in Coconut source)
            found = _coconut_match_set_name_found  #63 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #63 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((rest, found))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)
            if found:  #64 (line in Coconut source)
                return _coconut_tail_call_of(pure)((rest, found))  #64 (line in Coconut source)
            return _coconut_tail_call_of(second)(line)  #64 (line in Coconut source)

        return _coconut_lambda_0  #63 (line in Coconut source)
    return lambda line: (bind)(first(line), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: line, )))))  #63 (line in Coconut source)


# Words:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fallbackCompletion)  #58 (line in Coconut source)


if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def _escaped_break(esc: Maybe[str], is_space: _coconut.typing.Callable[[str], bool], line: str, found: str=_coconut.typing.cast(_coconut.typing.Any, ...)) -> (_coconut.typing.Tuple[str, str]):  #71 (line in Coconut source)
        """The word that the reversed line starts with, still reversed, without its escapes, and the rest of the line."""  #71 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        if _coconut.isinstance(esc, Just):  #80 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Just)(esc))[0]  #80 (line in Coconut source)
            if line[1:2] == e and (line[0] == e or is_space(line[0])):  #84 (line in Coconut source)
                return _escaped_break(Just(e), is_space, line[2:], found + line[0])  #86 (line in Coconut source)
        if line and not is_space(line[0]):  #87 (line in Coconut source)
            return _escaped_break(esc, is_space, line[1:], found + line[0])  #88 (line in Coconut source)
        return (found, line)  #89 (line in Coconut source)


else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('0 esc, is_space, line, found=""', {"esc": 'Maybe[str]', "is_space": '_coconut.typing.Callable[[str], bool]', "line": 'str', "found": 'str', "return": '(_coconut.typing.Tuple[str, str])'})  #71 (line in Coconut source)
    def _escaped_break(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """The word that the reversed line starts with, still reversed, without its escapes, and the rest of the line."""  #71 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #71 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #71 (line in Coconut source)
        while True:  #71 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #71 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #71 (line in Coconut source)
            if not _coconut_match_check_0:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("is_space" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("line" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 3 and "found" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #79 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("is_space")  #79 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("line")  #79 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found") if "found" in _coconut_match_kwargs else _coconut_sentinel  #79 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(  #79 (line in Coconut source)
                        Just) is _coconut_type else _coconut_checkable(Just)):  #80 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                        _coconut_match_set_name_is_space = _coconut_match_temp_2  #79 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_3  #79 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #79 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_5[0]  #79 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_sentinel:  #79 (line in Coconut source)
                                _coconut_match_temp_4 = ""  #79 (line in Coconut source)
                            _coconut_match_set_name_found = _coconut_match_temp_4  #79 (line in Coconut source)
                            if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                _coconut_match_check_0 = True  #79 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #79 (line in Coconut source)
                            _coconut_match_check_0 = None  #79 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Just, 'Just', 1, ())  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)
                    e = _coconut_match_set_name_e  #79 (line in Coconut source)
                    is_space = _coconut_match_set_name_is_space  #79 (line in Coconut source)
                    line = _coconut_match_set_name_line  #79 (line in Coconut source)
                    found = _coconut_match_set_name_found  #79 (line in Coconut source)
                    if line[1:2] == e and (line[0] == e or is_space(line[0])):  #84 (line in Coconut source)

                        try:  #86 (line in Coconut source)
                            _coconut_tre_check_0 = _escaped_break is _coconut_recursive_func_0  #86 (line in Coconut source)
                        except _coconut.NameError:  #86 (line in Coconut source)
                            _coconut_tre_check_0 = False  #86 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #86 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(Just(e), is_space, line[2:], found + line[0])  #86 (line in Coconut source)
                            continue  #86 (line in Coconut source)
                        else:  #86 (line in Coconut source)
                            return _coconut_tail_call_of(_escaped_break)(Just(e), is_space, line[2:], found + line[0])  #86 (line in Coconut source)

                    else:  #84 (line in Coconut source)
                        _coconut_match_check_0 = False  #79 (line in Coconut source)

            if not _coconut_match_check_0:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("esc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("is_space" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("line" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 3 and "found" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("esc")  #87 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("is_space")  #87 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("line")  #87 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found") if "found" in _coconut_match_kwargs else _coconut_sentinel  #87 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_6  #87 (line in Coconut source)
                    _coconut_match_set_name_is_space = _coconut_match_temp_7  #87 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_8  #87 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_match_temp_9 is _coconut_sentinel:  #87 (line in Coconut source)
                        _coconut_match_temp_9 = ""  #87 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_9  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #87 (line in Coconut source)
                    is_space = _coconut_match_set_name_is_space  #87 (line in Coconut source)
                    line = _coconut_match_set_name_line  #87 (line in Coconut source)
                    found = _coconut_match_set_name_found  #87 (line in Coconut source)
                    if line and not is_space(line[0]):  #87 (line in Coconut source)

                        try:  #88 (line in Coconut source)
                            _coconut_tre_check_0 = _escaped_break is _coconut_recursive_func_0  #88 (line in Coconut source)
                        except _coconut.NameError:  #88 (line in Coconut source)
                            _coconut_tre_check_0 = False  #88 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #88 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(esc, is_space, line[1:], found + line[0])  #88 (line in Coconut source)
                            continue  #88 (line in Coconut source)
                        else:  #88 (line in Coconut source)
                            return _coconut_tail_call_of(_escaped_break)(esc, is_space, line[1:], found + line[0])  #88 (line in Coconut source)

                    else:  #87 (line in Coconut source)
                        _coconut_match_check_0 = False  #87 (line in Coconut source)

            if not _coconut_match_check_0:  #89 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("line" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 3 and "found" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("line")  #89 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found") if "found" in _coconut_match_kwargs else _coconut_sentinel  #89 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_10  #89 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_match_temp_11 is _coconut_sentinel:  #89 (line in Coconut source)
                        _coconut_match_temp_11 = ""  #89 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_11  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_0 = True  #89 (line in Coconut source)
                if _coconut_match_check_0:  #89 (line in Coconut source)
                    line = _coconut_match_set_name_line  #89 (line in Coconut source)
                    found = _coconut_match_set_name_found  #89 (line in Coconut source)

                    return (found, line)  #89 (line in Coconut source)



            if not _coconut_match_check_0:  #71 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _escaped_break', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #71 (line in Coconut source)
            return None  #71 (line in Coconut source)

    _coconut_recursive_func_0 = _escaped_break  #71 (line in Coconut source)



if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def _escape(esc: Maybe[str], is_special: _coconut.typing.Callable[[str], bool], completion: Completion) -> Completion:  #92 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        if _coconut.isinstance(esc, Just):  #94 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Just)(esc))[0]  #94 (line in Coconut source)
            return completion._replace(  #94 (line in Coconut source)
                replacement="".join(  #95 (line in Coconut source)
                    [e + c if c == e or is_special(c) else c for c in completion.replacement]))  #96 (line in Coconut source)
        return completion  #99 (line in Coconut source)


else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_match_params('1 esc, is_special, completion', {"esc": 'Maybe[str]', "is_special": '_coconut.typing.Callable[[str], bool]', "completion": 'Completion', "return": 'Completion'})  #92 (line in Coconut source)
    def _escape(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not _coconut_match_check_1:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("is_special" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("completion" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("is_special")  #94 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("completion")  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #94 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    _coconut_match_set_name_is_special = _coconut_match_temp_13  #94 (line in Coconut source)
                    _coconut_match_set_name_completion = _coconut_match_temp_14  #94 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_15[0]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_1 = True  #94 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #94 (line in Coconut source)
                        _coconut_match_check_1 = None  #94 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, Just, 'Just', 1, ())  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                e = _coconut_match_set_name_e  #94 (line in Coconut source)
                is_special = _coconut_match_set_name_is_special  #94 (line in Coconut source)
                completion = _coconut_match_set_name_completion  #94 (line in Coconut source)

                return _coconut_tail_call_of(completion._replace)(  #94 (line in Coconut source)
                    replacement="".join(  #95 (line in Coconut source)
                        [e + c if c == e or is_special(c) else c for c in completion.replacement]))  #96 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("completion" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("completion")  #99 (line in Coconut source)
                _coconut_match_set_name_completion = _coconut_match_temp_16  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_1 = True  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                completion = _coconut_match_set_name_completion  #99 (line in Coconut source)

                return completion  #99 (line in Coconut source)



        if not _coconut_match_check_1:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _escape', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #92 (line in Coconut source)




def completeWordWithPrev_(  #102 (line in Coconut source)
    esc: Maybe[str],  #103 (line in Coconut source)
    isSpace: _coconut.typing.Callable[[str], bool],  #104 (line in Coconut source)
    func: _coconut.typing.Callable[[str, str], T.Any]  #105 (line in Coconut source)
    ) -> CompletionFunc:  #106 (line in Coconut source)
    """
    completeWordWithPrev' :: Monad m => Maybe Char -> (Char -> Bool) -> (String -> String -> m [Completion]) -> CompletionFunc m
    -- completeWord_, but func also gets what's before the word, reversed
    """  #110 (line in Coconut source)

    @_coconut_tco  #112 (line in Coconut source)
    def complete(line: (_coconut.typing.Tuple[str, str])) -> T.Any:  #112 (line in Coconut source)
        word, rest = _escaped_break(esc, isSpace, line[0])  #113 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #114 (line in Coconut source)
            lambda found: (rest, [_escape(esc, isSpace, x) for x in found]),  #115 (line in Coconut source)
            func(rest, word[::-1]))  #116 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(complete, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T})  #112 (line in Coconut source)


    return complete  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeWordWithPrev_)  #102 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def completeWordWithPrev(  #122 (line in Coconut source)
    esc: Maybe[str],  #123 (line in Coconut source)
    spaces: str,  #124 (line in Coconut source)
    func: _coconut.typing.Callable[[str, str], T.Any]  #125 (line in Coconut source)
    ) -> CompletionFunc:  #126 (line in Coconut source)
    """
    completeWordWithPrev :: Monad m => Maybe Char -> [Char] -> (String -> String -> m [Completion]) -> CompletionFunc m
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(completeWordWithPrev_)(esc, (_coconut_complex_partial(_coconut_in, {1: spaces}, 2, ())), func)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeWordWithPrev)  #122 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def completeWord_(  #133 (line in Coconut source)
    esc: Maybe[str],  #134 (line in Coconut source)
    isSpace: _coconut.typing.Callable[[str], bool],  #135 (line in Coconut source)
    func: _coconut.typing.Callable[[str], T.Any]  #136 (line in Coconut source)
    ) -> CompletionFunc:  #137 (line in Coconut source)
    """
    completeWord' :: Monad m => Maybe Char -> (Char -> Bool) -> (String -> m [Completion]) -> CompletionFunc m
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(completeWordWithPrev_)(esc, isSpace, lambda _, word: func(word))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeWord_)  #133 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def completeWord(esc: Maybe[str], spaces: str, func: _coconut.typing.Callable[[str], T.Any]) -> CompletionFunc:  #144 (line in Coconut source)
    """
    completeWord :: Monad m => Maybe Char -> [Char] -> (String -> m [Completion]) -> CompletionFunc m
    -- complete the word before the cursor with func; words are separated by
    --  the characters in spaces, unless they come after the escape character
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(completeWord_)(esc, (_coconut_complex_partial(_coconut_in, {1: spaces}, 2, ())), func)  #150 (line in Coconut source)


# Quoted words:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeWord)  #144 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def _split_at_quote(esc: Maybe[str], quotes: str, line: str, found: str=_coconut.typing.cast(_coconut.typing.Any, ...)) -> Maybe[(_coconut.typing.Tuple[str, str])]:  #156 (line in Coconut source)
        """What's after the last quote (which the reversed line has first), and what's before it."""  #156 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        if _coconut.isinstance(esc, Just):  #159 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Just)(esc))[0]  #159 (line in Coconut source)
            if line[1:2] == e and line[0] in quotes + e:  #159 (line in Coconut source)
                return _split_at_quote(Just(e), quotes, line[2:], found + line[0])  #160 (line in Coconut source)
        if line == "":  #161 (line in Coconut source)
            return Nothing()  #161 (line in Coconut source)
        return (  #162 (line in Coconut source)
            Just((found, line[1:]))  #163 (line in Coconut source)
            if line[0] in quotes  #164 (line in Coconut source)
            else _split_at_quote(esc, quotes, line[1:], found + line[0]))  #165 (line in Coconut source)


else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('0 esc, quotes, line, found=""', {"esc": 'Maybe[str]', "quotes": 'str', "line": 'str', "found": 'str', "return": 'Maybe[(_coconut.typing.Tuple[str, str])]'})  #156 (line in Coconut source)
    def _split_at_quote(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
        """What's after the last quote (which the reversed line has first), and what's before it."""  #156 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #156 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #156 (line in Coconut source)
        while True:  #156 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #156 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #156 (line in Coconut source)
            if not _coconut_match_check_2:  #159 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("quotes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("line" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 3 and "found" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #159 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("quotes")  #159 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("line")  #159 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found") if "found" in _coconut_match_kwargs else _coconut_sentinel  #159 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #159 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                        _coconut_match_set_name_quotes = _coconut_match_temp_18  #159 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_19  #159 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #159 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_21[0]  #159 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_match_temp_20 is _coconut_sentinel:  #159 (line in Coconut source)
                                _coconut_match_temp_20 = ""  #159 (line in Coconut source)
                            _coconut_match_set_name_found = _coconut_match_temp_20  #159 (line in Coconut source)
                            if not _coconut_match_kwargs:  #159 (line in Coconut source)
                                _coconut_match_check_2 = True  #159 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #159 (line in Coconut source)
                            _coconut_match_check_2 = None  #159 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #159 (line in Coconut source)
                if _coconut_match_check_2:  #159 (line in Coconut source)
                    e = _coconut_match_set_name_e  #159 (line in Coconut source)
                    quotes = _coconut_match_set_name_quotes  #159 (line in Coconut source)
                    line = _coconut_match_set_name_line  #159 (line in Coconut source)
                    found = _coconut_match_set_name_found  #159 (line in Coconut source)
                    if line[1:2] == e and line[0] in quotes + e:  #159 (line in Coconut source)

                        try:  #160 (line in Coconut source)
                            _coconut_tre_check_0 = _split_at_quote is _coconut_recursive_func_1  #160 (line in Coconut source)
                        except _coconut.NameError:  #160 (line in Coconut source)
                            _coconut_tre_check_0 = False  #160 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #160 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(Just(e), quotes, line[2:], found + line[0])  #160 (line in Coconut source)
                            continue  #160 (line in Coconut source)
                        else:  #160 (line in Coconut source)
                            return _coconut_tail_call_of(_split_at_quote)(Just(e), quotes, line[2:], found + line[0])  #160 (line in Coconut source)

                    else:  #159 (line in Coconut source)
                        _coconut_match_check_2 = False  #159 (line in Coconut source)

            if not _coconut_match_check_2:  #161 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and (not (_coconut_match_args_len > 3 and "found" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                    if _coconut_match_args[2] == "":  #161 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found") if "found" in _coconut_match_kwargs else _coconut_sentinel  #161 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_22 is _coconut_sentinel:  #161 (line in Coconut source)
                            _coconut_match_temp_22 = ""  #161 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_22  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_2 = True  #161 (line in Coconut source)
                if _coconut_match_check_2:  #161 (line in Coconut source)
                    found = _coconut_match_set_name_found  #161 (line in Coconut source)

                    return _coconut_tail_call_of(Nothing)()  #161 (line in Coconut source)

            if not _coconut_match_check_2:  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("esc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("quotes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("line" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 3 and "found" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("esc")  #162 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("quotes")  #162 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("line")  #162 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found") if "found" in _coconut_match_kwargs else _coconut_sentinel  #162 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_23  #162 (line in Coconut source)
                    _coconut_match_set_name_quotes = _coconut_match_temp_24  #162 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_25  #162 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_match_temp_26 is _coconut_sentinel:  #162 (line in Coconut source)
                        _coconut_match_temp_26 = ""  #162 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_26  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_2 = True  #162 (line in Coconut source)
                if _coconut_match_check_2:  #162 (line in Coconut source)
                    esc = _coconut_match_set_name_esc  #162 (line in Coconut source)
                    quotes = _coconut_match_set_name_quotes  #162 (line in Coconut source)
                    line = _coconut_match_set_name_line  #162 (line in Coconut source)
                    found = _coconut_match_set_name_found  #162 (line in Coconut source)

                    if line[0] in quotes:  #164 (line in Coconut source)
                        return _coconut_tail_call_of(Just)((found, line[1:]))  #163 (line in Coconut source)
                    try:  #165 (line in Coconut source)
                        _coconut_tre_check_0 = _split_at_quote is _coconut_recursive_func_1  #165 (line in Coconut source)
                    except _coconut.NameError:  #165 (line in Coconut source)
                        _coconut_tre_check_0 = False  #165 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #165 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(esc, quotes, line[1:], found + line[0])  #162 (line in Coconut source)
                        continue  #162 (line in Coconut source)
                    else:  #165 (line in Coconut source)
                        return _coconut_tail_call_of(_split_at_quote)(esc, quotes, line[1:], found + line[0])  #165 (line in Coconut source)




            if not _coconut_match_check_2:  #156 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _split_at_quote', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #156 (line in Coconut source)
            return None  #156 (line in Coconut source)

    _coconut_recursive_func_1 = _split_at_quote  #156 (line in Coconut source)



def _is_unquoted(esc: Maybe[str], quotes: str, line: str) -> bool:  #169 (line in Coconut source)
    _coconut_case_match_to_0 = _split_at_quote(esc, quotes, line)  #170 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #171 (line in Coconut source)
    if TYPE_CHECKING:  #171 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #171 (line in Coconut source)
        rest = _coconut_sentinel  #171 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #171 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #171 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_temp_27[0]  #171 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 2):  #171 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_28[1]  #171 (line in Coconut source)
                _coconut_case_match_check_0 = True  #171 (line in Coconut source)
    if _coconut_case_match_check_0:  #171 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #171 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #171 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((_, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #171 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #171 (line in Coconut source)
        return not _is_unquoted(esc, quotes, rest)  #171 (line in Coconut source)
    return True  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_unquoted)  #169 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _add_quotes(completion: Completion) -> Completion:  #175 (line in Coconut source)
    return _coconut_tail_call_of(completion._replace)(  #176 (line in Coconut source)
        replacement='"' + completion.replacement + ('"' if completion.isFinished else ""))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_quotes)  #175 (line in Coconut source)


def completeQuotedWord(  #181 (line in Coconut source)
    esc: Maybe[str],  #182 (line in Coconut source)
    quotes: str,  #183 (line in Coconut source)
    func: _coconut.typing.Callable[[str], T.Any],  #184 (line in Coconut source)
    alternative: CompletionFunc  #185 (line in Coconut source)
    ) -> CompletionFunc:  #186 (line in Coconut source)
    """
    completeQuotedWord :: Monad m => Maybe Char -> [Char] -> (String -> m [Completion]) -> CompletionFunc m -> CompletionFunc m
    -- complete what's after an open quote with func, or, if there isn't
    --  one, use alternative
    """  #191 (line in Coconut source)

    if TYPE_CHECKING:  #193 (line in Coconut source)
        @_coconut_tco  #193 (line in Coconut source)
        def complete(line: (_coconut.typing.Tuple[str, str]), split: Maybe[(_coconut.typing.Tuple[str, str])]) -> T.Any:  #193 (line in Coconut source)

            _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
            if _coconut.isinstance(split, Just) and _coconut.bool():  #195 (line in Coconut source)
                _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(split))[0]  #195 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #195 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_0) == 2  #195 (line in Coconut source)
                word = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #195 (line in Coconut source)
                rest = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #195 (line in Coconut source)
                if _is_unquoted(esc, quotes, rest):  #195 (line in Coconut source)
                    return fmap(  #195 (line in Coconut source)
                        lambda found: (  #196 (line in Coconut source)
                            rest, [_add_quotes(_escape(esc, (_coconut_complex_partial(_coconut_in, {1: quotes}, 2, ())), x)) for x in found]),  #197 (line in Coconut source)
                        func(word[::-1]))  #199 (line in Coconut source)
            return alternative(line)  #201 (line in Coconut source)

    else:  #193 (line in Coconut source)
        @_coconut_tco  #193 (line in Coconut source)
        @_coconut_match_params('2 line, split', {"line": '(_coconut.typing.Tuple[str, str])', "split": 'Maybe[(_coconut.typing.Tuple[str, str])]', "return": 'T.Any'}, closure={"_coconut": lambda: _coconut, "str": lambda: str, "Maybe": lambda: Maybe, "T": lambda: T})  #193 (line in Coconut source)
        def complete(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #193 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
            if not _coconut_match_check_3:  #195 (line in Coconut source)
                if _coconut_match_args_len == 2:  #195 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1]  #195 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #195 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Just, 'Just', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #195 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_temp_30[0]  #195 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 2):  #195 (line in Coconut source)
                                _coconut_match_set_name_word = _coconut_match_temp_31[0]  #195 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_31[1]  #195 (line in Coconut source)
                                if not _coconut_match_kwargs:  #195 (line in Coconut source)
                                    _coconut_match_check_3 = True  #195 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #195 (line in Coconut source)
                            _coconut_match_check_3 = None  #195 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_29, Just, 'Just', 1, ())  #195 (line in Coconut source)
                if _coconut_match_check_3:  #195 (line in Coconut source)
                    word = _coconut_match_set_name_word  #195 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #195 (line in Coconut source)
                    if _is_unquoted(esc, quotes, rest):  #195 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #195 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, Just((word, rest)) if _is_unquoted(esc, quotes, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)

                        return _coconut_tail_call_of(fmap)(  #195 (line in Coconut source)
                            lambda found: (  #196 (line in Coconut source)
                                rest, [_add_quotes(_escape(esc, (_coconut_complex_partial(_coconut_in, {1: quotes}, 2, ())), x)) for x in found]),  #197 (line in Coconut source)
                            func(word[::-1]))  #199 (line in Coconut source)
                    else:  #195 (line in Coconut source)
                        _coconut_match_check_3 = False  #195 (line in Coconut source)

            if not _coconut_match_check_3:  #201 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("line" not in _coconut_match_kwargs):  #201 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_args[0]  #201 (line in Coconut source)
                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                        _coconut_match_check_3 = True  #201 (line in Coconut source)
                if _coconut_match_check_3:  #201 (line in Coconut source)
                    line = _coconut_match_set_name_line  #201 (line in Coconut source)

                    return _coconut_tail_call_of(alternative)(line)  #201 (line in Coconut source)


            if not _coconut_match_check_3:  #193 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def complete', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #193 (line in Coconut source)




    return lambda line: complete(line, _split_at_quote(esc, quotes, line[0]))  #203 (line in Coconut source)


# File names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeQuotedWord)  #181 (line in Coconut source)


if TYPE_CHECKING:  #209 (line in Coconut source)
    def _fixed(directory: str) -> str:  #209 (line in Coconut source)

        if directory == "":  #211 (line in Coconut source)
            return "."  #211 (line in Coconut source)
        _coconut_case_item_1 = directory  #212 (line in Coconut source)
        if _coconut.bool():  #214 (line in Coconut source)
            rest = _coconut_sentinel  #212 (line in Coconut source)
            if rest and isPathSeparator(rest[0]):  #214 (line in Coconut source)
                return _os.path.expanduser("~") + rest  #215 (line in Coconut source)
        return directory  #216 (line in Coconut source)


else:  #209 (line in Coconut source)
    @_coconut_match_params('0 directory', {"directory": 'str', "return": 'str'})  #209 (line in Coconut source)
    def _fixed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        if not _coconut_match_check_4:  #211 (line in Coconut source)
            if _coconut_match_args_len == 1:  #211 (line in Coconut source)
                if _coconut_match_args[0] == "":  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_4 = True  #211 (line in Coconut source)
            if _coconut_match_check_4:  #211 (line in Coconut source)

                return "."  #211 (line in Coconut source)

        if not _coconut_match_check_4:  #212 (line in Coconut source)
            if _coconut_match_args_len == 1:  #212 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("~")):  #212 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0][1:]  #212 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_32  #212 (line in Coconut source)
                    if not _coconut_match_kwargs:  #212 (line in Coconut source)
                        _coconut_match_check_4 = True  #212 (line in Coconut source)
            if _coconut_match_check_4:  #212 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #212 (line in Coconut source)
                if rest and isPathSeparator(rest[0]):  #214 (line in Coconut source)

                    return _os.path.expanduser("~") + rest  #215 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_4 = False  #212 (line in Coconut source)

        if not _coconut_match_check_4:  #216 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("directory" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("directory")  #216 (line in Coconut source)
                _coconut_match_set_name_directory = _coconut_match_temp_33  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_4 = True  #216 (line in Coconut source)
            if _coconut_match_check_4:  #216 (line in Coconut source)
                directory = _coconut_match_set_name_directory  #216 (line in Coconut source)

                return directory  #216 (line in Coconut source)



        if _coconut_match_check_4 is False:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fixed', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)




def _list_files(path: str) -> T.List[Completion]:  #219 (line in Coconut source)
    directory, start = splitFileName(path)  #220 (line in Coconut source)
    place = _fixed(directory)  #221 (line in Coconut source)
    return [  #222 (line in Coconut source)
        Completion(  #223 (line in Coconut source)
            addTrailingPathSeparator(full) if is_directory else full,  #224 (line in Coconut source)
            name,  #225 (line in Coconut source)
            not is_directory)  #226 (line in Coconut source)
        for name in sorted(_os.listdir(place) if _os.path.isdir(place) else [])  #228 (line in Coconut source)
        if name.startswith(start)  #229 (line in Coconut source)
        for full,  #230 (line in Coconut source)
        is_directory in [  #231 (line in Coconut source)
            (replaceFileName(path, name), _os.path.isdir(_os.path.join(place, name))),]]  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_files)  #219 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def listFiles(path: str) -> T.Any:  #237 (line in Coconut source)
    """
    listFiles :: MonadIO m => FilePath -> m [Completion]
    -- the files whose paths start with path
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(IO(lambda: _list_files(path)))  #242 (line in Coconut source)


#: filenameWordBreakChars :: String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(listFiles)  #237 (line in Coconut source)


filenameWordBreakChars = " \t\n`@$><=;|&{("  #246 (line in Coconut source)

#: completeFilename :: MonadIO m => CompletionFunc m
completeFilename: CompletionFunc = completeQuotedWord(  #249 (line in Coconut source)
    Just("\\"), "\"'", listFiles,  #250 (line in Coconut source)
    completeWord(Just("\\"), "\"'" + filenameWordBreakChars, listFiles))  #251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #249 (line in Coconut source)


__all__ = [  #255 (line in Coconut source)
    "Completion",  #256 (line in Coconut source)
    "simpleCompletion",  #257 (line in Coconut source)
    "noCompletion",  #258 (line in Coconut source)
    "fallbackCompletion",  #259 (line in Coconut source)
    "completeWordWithPrev_",  #260 (line in Coconut source)
    "completeWordWithPrev",  #261 (line in Coconut source)
    "completeWord_",  #262 (line in Coconut source)
    "completeWord",  #263 (line in Coconut source)
    "completeQuotedWord",  #264 (line in Coconut source)
    "listFiles",  #265 (line in Coconut source)
    "filenameWordBreakChars",  #266 (line in Coconut source)
    "completeFilename",  #267 (line in Coconut source)
    "CompletionFunc"]  #268 (line in Coconut source)
