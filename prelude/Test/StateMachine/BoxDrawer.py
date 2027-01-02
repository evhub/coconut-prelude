#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfa8c0479

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/StateMachine/BoxDrawer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.StateMachine.BoxDrawer: pictures of what several threads did, with a
column for each.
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


class _coconut_union_EventType(_coconut.union_base):  #9 (line in Coconut source)
    """
    data EventType = Open | Close
    """  #12 (line in Coconut source)
    __slots__ = ()  #9 (line in Coconut source)
    if TYPE_CHECKING:  #9 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Open], _coconut.typing.Type[Close]], ...]]'  #9 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EventType]]'  #9 (line in Coconut source)
    else:  #9 (line in Coconut source)
        _coconut_union_variants = ('Open', 'Close')  #9 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_EventType = _coconut.class_named(_coconut_py_str('EventType'))(_coconut_union_EventType)  #9 (line in Coconut source)
class Open(_coconut_union_EventType, _coconut.collections.namedtuple("Open", ()), _coconut.union_variant):  #13 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ()  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)

class Close(_coconut_union_EventType, _coconut.collections.namedtuple("Close", ()), _coconut.union_variant):  #14 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ()  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)



# A row of a thread's column has a kind and a text.
if TYPE_CHECKING:  #9 (line in Coconut source)
    EventType: _coconut.typing.TypeAlias = Open | Close  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    _coconut_union_EventType.__union_variants__ = (Open, Close)  #9 (line in Coconut source)
    _coconut_union_EventType.__union__ = _coconut_union_EventType  #9 (line in Coconut source)
    EventType = _coconut_union_EventType  #9 (line in Coconut source)

if TYPE_CHECKING:  #18 (line in Coconut source)
    _Row = _coconut.TypeAliasType("_Row", '(_coconut.typing.Tuple[str, str])')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _Row = _coconut_type_alias('_Row', '(_coconut.typing.Tuple[str, str])', _coconut.globals())  #18 (line in Coconut source)


_IDLE: _Row = ("idle", "")  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)

#: what's on both sides of each kind of row, which it's filled up between
_SIDES: T.Dict[str, (_coconut.typing.Tuple[str, str, str])] = {  #23 (line in Coconut source)
    "top": ("┌", "─", "┐"),  #24 (line in Coconut source)
    "call": ("│ ", " ", " │"),  #25 (line in Coconut source)
    "busy": ("│", " ", "│"),  #26 (line in Coconut source)
    "idle": ("", " ", ""),  #27 (line in Coconut source)
    "return": ("│ ", " ", " │"),  #28 (line in Coconut source)
    "bottom": ("└", "─", "┘")}  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def _width(row: _Row) -> int:  #33 (line in Coconut source)
    """How wide a column has to be for a row (with no less than Haskell's)."""  #34 (line in Coconut source)
    return _coconut_tail_call_of({"idle": 0, "busy": 2, "call": len(row[1]) + 4, "return": len(row[1]) + 6}.get)(  #35 (line in Coconut source)
        row[0], 2)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #33 (line in Coconut source)


def _drawn(width: int, row: _Row) -> str:  #40 (line in Coconut source)
    _coconut_where_kind_0, _coconut_where_text_0 = row  #44 (line in Coconut source)
    _coconut_where_left_0, _coconut_where_fill_0, _coconut_where_right_0 = _SIDES[_coconut_where_kind_0]  #45 (line in Coconut source)
    _coconut_where_room_0 = width - len(_coconut_where_left_0) - len(_coconut_where_right_0)  #46 (line in Coconut source)


    return _coconut_where_left_0 + (  #41 (line in Coconut source)
        ("→ " + _coconut_where_text_0).rjust(_coconut_where_room_0) if _coconut_where_kind_0 == "return" else _coconut_where_text_0.ljust(_coconut_where_room_0, _coconut_where_fill_0)) + _coconut_where_right_0  #42 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #40 (line in Coconut source)


def exec_(  #49 (line in Coconut source)
    before: _coconut.typing.Sequence[str],  #50 (line in Coconut source)
    events: _coconut.typing.Iterable[(_coconut.typing.Tuple[EventType, int, str])],  #51 (line in Coconut source)
    threads: int=2  #52 (line in Coconut source)
    ) -> T.List[str]:  #53 (line in Coconut source)
    """
    exec :: [(EventType, Pid)] -> Fork [String] -> Doc ann
    -- the lines of a picture. The texts of the commands and responses that were there before the
    -- threads come first, and each event is of a thread, from 1, with the text of its command or response
    """  #58 (line in Coconut source)
    _coconut_where_first_0 = [row for called, response in groupsof(2, before) for row in [  #62 (line in Coconut source)
        ("top", ""), ("call", called), ("return", response), ("bottom", "")]]  #63 (line in Coconut source)
    _coconut_where_table_0 = _table(list(events), threads)  #65 (line in Coconut source)
    _coconut_where_widths_0 = [max(map(_width, column)) for column in zip(*_coconut_where_table_0)]  #66 (line in Coconut source)


    return [_drawn(max(map(_width, _coconut_where_first_0), default=0), row) for row in _coconut_where_first_0] + [  #59 (line in Coconut source)
        " │ ".join(map(_drawn, _coconut_where_widths_0, rows)) for rows in _coconut_where_table_0]  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(exec_)  #49 (line in Coconut source)


def _table(events: T.List[(_coconut.typing.Tuple[EventType, int, str])], threads: int) -> T.List[T.List[_Row]]:  #69 (line in Coconut source)
    """The rows of all of the threads' columns: two for each event."""  #70 (line in Coconut source)
    return [[  #71 (line in Coconut source)
            row if i == thread else (("busy", "") if i in busy else _IDLE)  #73 (line in Coconut source)
            for i in range(1, threads + 1)]  #74 (line in Coconut source)
        for k, (kind, thread, text) in enumerate(events)  #76 (line in Coconut source)
        for busy in (_busy(events[:k]),)  #77 (line in Coconut source)
        for row in (  #78 (line in Coconut source)
            [("top", ""), ("call", text)]  #79 (line in Coconut source)
            if kind == Open()  #80 (line in Coconut source)
            else [("return", text), ("bottom", "")])]  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table)  #69 (line in Coconut source)


def _busy(events: T.List[(_coconut.typing.Tuple[EventType, int, str])]) -> set[int]:  #86 (line in Coconut source)
    """The threads that are in the middle of a command after some events."""  #87 (line in Coconut source)
    if TYPE_CHECKING:  #88 (line in Coconut source)
        _coconut_lambda_0 = (lambda threads, _coconut_lambda_arg_1: ([((  #89 (line in Coconut source)
                threads | {thread} if kind == Open() else threads - {thread})) for  #90 (line in Coconut source)
            [kind, thread, _coconut_wildcard] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #89 (line in Coconut source)
    else:  #88 (line in Coconut source)
        @_coconut_match_params('2 threads, _coconut_match_arg_1')  #88 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_set_name_threads = _coconut.unmatched  #88 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut.unmatched  #88 (line in Coconut source)
                _coconut_match_set_name_thread = _coconut.unmatched  #88 (line in Coconut source)
                threads = _coconut.unmatched  #88 (line in Coconut source)
                kind = _coconut.unmatched  #88 (line in Coconut source)
                thread = _coconut.unmatched  #88 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("threads" not in _coconut_match_kwargs)):  #88 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (threads, (kind, thread, _))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
            _coconut_match_set_name_threads = _coconut_match_args[0]  #88 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[1]  #88 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #88 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (threads, (kind, thread, _))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut_match_temp_0[0]  #88 (line in Coconut source)
            _coconut_match_set_name_thread = _coconut_match_temp_0[1]  #88 (line in Coconut source)
            if _coconut_match_kwargs:  #88 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (threads, (kind, thread, _))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
            threads = _coconut_match_set_name_threads  #88 (line in Coconut source)
            kind = _coconut_match_set_name_kind  #88 (line in Coconut source)
            thread = _coconut_match_set_name_thread  #88 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #88 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (threads, (kind, thread, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)
            return (threads | {thread} if kind == Open() else threads - {thread})  #90 (line in Coconut source)

    return reduce(  #88 (line in Coconut source)
        (((lambda threads, _coconut_lambda_arg_1: ([((  #89 (line in Coconut source)
            threads | {thread} if kind == Open() else threads - {thread})) for  #90 (line in Coconut source)
        [kind, thread, _coconut_wildcard] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #89 (line in Coconut source)
        events,  #92 (line in Coconut source)
        set())  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_busy)  #86 (line in Coconut source)


__all__ = ["EventType", "Open", "Close", "exec_"]  #97 (line in Coconut source)
