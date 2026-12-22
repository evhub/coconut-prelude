#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcc985b35

# Compiled with Coconut version 3.4.0-post_dev14
# This file was compiled from ../../../prelude-source/Data/Algorithm/DiffOutput.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Algorithm.DiffOutput (the Diff package): diffs of lines, in the format of
the diff command.

    putStr(ppDiff(getGroupedDiff(lines(old), lines(new))))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev14', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)
import re as _re  #9 (line in Coconut source)

from prelude.Data.Algorithm.Diff import Diff  #11 (line in Coconut source)
from prelude.Data.Algorithm.Diff import First  #11 (line in Coconut source)
from prelude.Data.Algorithm.Diff import Second  #11 (line in Coconut source)
from prelude.Data.Algorithm.Diff import Both  #11 (line in Coconut source)


class LineRange(_coconut.typing.NamedTuple("LineRange", [("lrNumbers", '(_coconut.typing.Tuple[int, int])'), ("lrContents", 'T.List[str]')])):  #14 (line in Coconut source)
    """
    data LineRange = LineRange {lrNumbers :: (LineNo, LineNo), lrContents :: [String]}
    -- the first and last line, counting from 1
    """  #18 (line in Coconut source)


    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('lrNumbers', 'lrContents')  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        lrNumbers: (_coconut.typing.Tuple[int, int])  #14 (line in Coconut source)
        lrContents: T.List[str]  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lrNumbers, lrContents,) = _coconut.data_field_getters(2)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lrNumbers', 'lrContents'))  #14 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #21 (line in Coconut source)
class _coconut_union_DiffOperation(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
    """
    data DiffOperation a = Deletion a LineNo | Addition a LineNo | Change a a
    """  #24 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_DiffOperation[_coconut.typing.Any]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DiffOperation[_coconut.typing.Any]]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('Deletion', 'Addition', 'Change')  #21 (line in Coconut source)
_coconut.class_named(_coconut_py_str('DiffOperation'))(_coconut_union_DiffOperation)  #21 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_Deletion(_coconut.typing.Tuple['_coconut_typevar_A_0', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __match_args__ = ('left', 'line')  #25 (line in Coconut source)
        def __new__(cls, left: '_coconut_typevar_A_0', line: 'int'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def left(self) -> '_coconut_typevar_A_0':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def line(self) -> 'int':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_Deletion(_coconut.typing.NamedTuple("Deletion", [("left", '_coconut_typevar_A_0'), ("line", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class Deletion(_coconut_union_DiffOperation[_coconut_typevar_A_0], _coconut_data_fields_Deletion[_coconut_typevar_A_0], _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('left', 'line')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        left: _coconut_typevar_A_0  #25 (line in Coconut source)
        line: int  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, line,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'line'))  #25 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_Addition(_coconut.typing.Tuple['_coconut_typevar_A_0', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #26 (line in Coconut source)
        __match_args__ = ('right', 'line')  #26 (line in Coconut source)
        def __new__(cls, right: '_coconut_typevar_A_0', line: 'int'):  #26 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def right(self) -> '_coconut_typevar_A_0':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def line(self) -> 'int':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    class _coconut_data_fields_Addition(_coconut.typing.NamedTuple("Addition", [("right", '_coconut_typevar_A_0'), ("line", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #26 (line in Coconut source)
        __slots__ = ()  #26 (line in Coconut source)
class Addition(_coconut_union_DiffOperation[_coconut_typevar_A_0], _coconut_data_fields_Addition[_coconut_typevar_A_0], _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('right', 'line')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        right: _coconut_typevar_A_0  #26 (line in Coconut source)
        line: int  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (right, line,) = _coconut.data_field_getters(2)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('right', 'line'))  #26 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_Change(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
        __match_args__ = ('left', 'right')  #27 (line in Coconut source)
        def __new__(cls, left: '_coconut_typevar_A_0', right: '_coconut_typevar_A_0'):  #27 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def left(self) -> '_coconut_typevar_A_0':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def right(self) -> '_coconut_typevar_A_0':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_Change(_coconut.typing.NamedTuple("Change", [("left", '_coconut_typevar_A_0'), ("right", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
class Change(_coconut_union_DiffOperation[_coconut_typevar_A_0], _coconut_data_fields_Change[_coconut_typevar_A_0], _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('left', 'right')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        left: _coconut_typevar_A_0  #27 (line in Coconut source)
        right: _coconut_typevar_A_0  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #27 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    DiffOperation = _coconut.typing.Union[Deletion[_coconut_typevar_A_0], Addition[_coconut_typevar_A_0], Change[_coconut_typevar_A_0]]  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_DiffOperation.__union_variants__ = (Deletion, Addition, Change)  #21 (line in Coconut source)
    _coconut_union_DiffOperation.__union__ = _coconut_union_DiffOperation  #21 (line in Coconut source)
    DiffOperation = _coconut_union_DiffOperation  #21 (line in Coconut source)

def _range(start: int, contents: T.List[str]) -> LineRange:  #30 (line in Coconut source)
    return LineRange((start, start + len(contents) - 1), contents)  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_range)  #30 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def _operations(left: int, right: int, diffs: T.List[Diff[T.List[str]]], done: T.List[DiffOperation[LineRange]]) -> T.List[DiffOperation[LineRange]]:  #34 (line in Coconut source)
        """The operations that some differences make, starting at a line of each file."""  #34 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    @_coconut_match_params('3 left, right, diffs, done', {"left": 'int', "right": 'int', "diffs": 'T.List[Diff[T.List[str]]]', "done": 'T.List[DiffOperation[LineRange]]', "return": 'T.List[DiffOperation[LineRange]]'})  #35 (line in Coconut source)
    def _operations(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)
        """The operations that some differences make, starting at a line of each file."""  #34 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #34 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #34 (line in Coconut source)
        while True:  #34 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)

            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #34 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
                if TYPE_CHECKING:  #39 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #39 (line in Coconut source)
                    done = _coconut_sentinel  #39 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[2]  #39 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #39 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 0):  #39 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_1  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    done = _coconut_match_set_name_done  #39 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #39 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _operations:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #39 (line in Coconut source)

                    return done  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                if not TYPE_CHECKING:  #40 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[2]) if (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence)) else -1) if 3 <= _coconut_match_args_len <= 4 else -1  #40 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #40 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
                    if TYPE_CHECKING:  #40 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #40 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #40 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_sentinel  #40 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_sentinel  #40 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_sentinel  #40 (line in Coconut source)
                        left = _coconut_sentinel  #40 (line in Coconut source)
                        right = _coconut_sentinel  #40 (line in Coconut source)
                        xs = _coconut_sentinel  #40 (line in Coconut source)
                        rest = _coconut_sentinel  #40 (line in Coconut source)
                        done = _coconut_sentinel  #40 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("left" not in _coconut_match_kwargs) and ("right" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_args[0]  #40 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_args[1]  #40 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[2]  #40 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #40 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) >= 1):  #40 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_2[0]  #40 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_3  #40 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_4, Both):  #40 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Both, 'Both', 2)  #40 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut.list(_coconut_match_temp_2[1:])  #40 (line in Coconut source)
                                if _coconut_match_temp_5 is not None:  #40 (line in Coconut source)
                                    _coconut_match_set_name_xs = _coconut_match_temp_5[0]  #40 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_6  #40 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                        _coconut_match_check_0 = True  #40 (line in Coconut source)
                    if _coconut_match_check_0:  #40 (line in Coconut source)
                        left = _coconut_match_set_name_left  #40 (line in Coconut source)
                        right = _coconut_match_set_name_right  #40 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #40 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #40 (line in Coconut source)
                        done = _coconut_match_set_name_done  #40 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #40 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _operations:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #40 (line in Coconut source)

                        try:  #40 (line in Coconut source)
                            _coconut_tre_check_0 = _operations is _coconut_recursive_func_0  #40 (line in Coconut source)
                        except _coconut.NameError:  #40 (line in Coconut source)
                            _coconut_tre_check_0 = False  #40 (line in Coconut source)
                        if _coconut_tre_check_0:  #40 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(left + len(xs), right + len(xs), rest, done)  #40 (line in Coconut source)
                            continue  #40 (line in Coconut source)
                        else:  #40 (line in Coconut source)
                            return _coconut_tail_call_of(_operations)(left + len(xs), right + len(xs), rest, done)  #40 (line in Coconut source)


            if not _coconut_match_check_0:  #41 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 2:  #41 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
                    if TYPE_CHECKING:  #41 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #41 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #41 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #41 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_sentinel  #41 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_sentinel  #41 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_sentinel  #41 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_sentinel  #41 (line in Coconut source)
                        left = _coconut_sentinel  #41 (line in Coconut source)
                        right = _coconut_sentinel  #41 (line in Coconut source)
                        xs = _coconut_sentinel  #41 (line in Coconut source)
                        ys = _coconut_sentinel  #41 (line in Coconut source)
                        rest = _coconut_sentinel  #41 (line in Coconut source)
                        done = _coconut_sentinel  #41 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("left" not in _coconut_match_kwargs) and ("right" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_args[0]  #41 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_args[1]  #41 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[2]  #41 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #41 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) >= 2):  #41 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_7[0]  #41 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_7[1]  #41 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_8  #41 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_9, First)) and (_coconut.isinstance(_coconut_match_temp_10, Second)):  #41 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, First, 'First', 1)  #41 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Second, 'Second', 1)  #41 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut.list(_coconut_match_temp_7[2:])  #41 (line in Coconut source)
                                if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_12 is not None):  #41 (line in Coconut source)
                                    _coconut_match_set_name_xs = _coconut_match_temp_11[0]  #41 (line in Coconut source)
                                    _coconut_match_set_name_ys = _coconut_match_temp_12[0]  #41 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_13  #41 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                        _coconut_match_check_0 = True  #41 (line in Coconut source)
                    if _coconut_match_check_0:  #41 (line in Coconut source)
                        left = _coconut_match_set_name_left  #41 (line in Coconut source)
                        right = _coconut_match_set_name_right  #41 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #41 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #41 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #41 (line in Coconut source)
                        done = _coconut_match_set_name_done  #41 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #41 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _operations:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #41 (line in Coconut source)

                        return _coconut_tail_call_of(_change)(left, right, xs, ys, rest, done)  #41 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 2:  #42 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
                    if TYPE_CHECKING:  #42 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #42 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #42 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #42 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_sentinel  #42 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_sentinel  #42 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_sentinel  #42 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_sentinel  #42 (line in Coconut source)
                        left = _coconut_sentinel  #42 (line in Coconut source)
                        right = _coconut_sentinel  #42 (line in Coconut source)
                        ys = _coconut_sentinel  #42 (line in Coconut source)
                        xs = _coconut_sentinel  #42 (line in Coconut source)
                        rest = _coconut_sentinel  #42 (line in Coconut source)
                        done = _coconut_sentinel  #42 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("left" not in _coconut_match_kwargs) and ("right" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_args[0]  #42 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_args[1]  #42 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_args[2]  #42 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #42 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) >= 2):  #42 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14[0]  #42 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_14[1]  #42 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_15  #42 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_16, Second)) and (_coconut.isinstance(_coconut_match_temp_17, First)):  #42 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Second, 'Second', 1)  #42 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, First, 'First', 1)  #42 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut.list(_coconut_match_temp_14[2:])  #42 (line in Coconut source)
                                if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_19 is not None):  #42 (line in Coconut source)
                                    _coconut_match_set_name_ys = _coconut_match_temp_18[0]  #42 (line in Coconut source)
                                    _coconut_match_set_name_xs = _coconut_match_temp_19[0]  #42 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_20  #42 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                        _coconut_match_check_0 = True  #42 (line in Coconut source)
                    if _coconut_match_check_0:  #42 (line in Coconut source)
                        left = _coconut_match_set_name_left  #42 (line in Coconut source)
                        right = _coconut_match_set_name_right  #42 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #42 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #42 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #42 (line in Coconut source)
                        done = _coconut_match_set_name_done  #42 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #42 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _operations:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #42 (line in Coconut source)

                        return _coconut_tail_call_of(_change)(left, right, xs, ys, rest, done)  #42 (line in Coconut source)

            if not _coconut_match_check_0:  #43 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #43 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
                    if TYPE_CHECKING:  #43 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #43 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #43 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #43 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_sentinel  #43 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_sentinel  #43 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_sentinel  #43 (line in Coconut source)
                        left = _coconut_sentinel  #43 (line in Coconut source)
                        right = _coconut_sentinel  #43 (line in Coconut source)
                        ys = _coconut_sentinel  #43 (line in Coconut source)
                        rest = _coconut_sentinel  #43 (line in Coconut source)
                        done = _coconut_sentinel  #43 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("left" not in _coconut_match_kwargs) and ("right" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_args[0]  #43 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_args[1]  #43 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[2]  #43 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #43 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) >= 1):  #43 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_21[0]  #43 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_22  #43 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_23, Second):  #43 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Second, 'Second', 1)  #43 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut.list(_coconut_match_temp_21[1:])  #43 (line in Coconut source)
                                if _coconut_match_temp_24 is not None:  #43 (line in Coconut source)
                                    _coconut_match_set_name_ys = _coconut_match_temp_24[0]  #43 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_25  #43 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                        _coconut_match_check_0 = True  #43 (line in Coconut source)
                    if _coconut_match_check_0:  #43 (line in Coconut source)
                        left = _coconut_match_set_name_left  #43 (line in Coconut source)
                        right = _coconut_match_set_name_right  #43 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #43 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #43 (line in Coconut source)
                        done = _coconut_match_set_name_done  #43 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #43 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _operations:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #43 (line in Coconut source)

                        try:  #44 (line in Coconut source)
                            _coconut_tre_check_0 = _operations is _coconut_recursive_func_0  #44 (line in Coconut source)
                        except _coconut.NameError:  #44 (line in Coconut source)
                            _coconut_tre_check_0 = False  #44 (line in Coconut source)
                        if _coconut_tre_check_0:  #44 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(left, right + len(ys), rest, done + [Addition(_range(right, ys), left - 1),])  #44 (line in Coconut source)
                            continue  #44 (line in Coconut source)
                        else:  #44 (line in Coconut source)
                            return _coconut_tail_call_of(_operations)(left, right + len(ys), rest, done + [Addition(_range(right, ys), left - 1),])  #44 (line in Coconut source)


            if not _coconut_match_check_0:  #45 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #45 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
                    if TYPE_CHECKING:  #45 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #45 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #45 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_sentinel  #45 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_sentinel  #45 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_sentinel  #45 (line in Coconut source)
                        left = _coconut_sentinel  #45 (line in Coconut source)
                        right = _coconut_sentinel  #45 (line in Coconut source)
                        xs = _coconut_sentinel  #45 (line in Coconut source)
                        rest = _coconut_sentinel  #45 (line in Coconut source)
                        done = _coconut_sentinel  #45 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("left" not in _coconut_match_kwargs) and ("right" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_args[0]  #45 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_args[1]  #45 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[2]  #45 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #45 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) >= 1):  #45 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_temp_26[0]  #45 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_27  #45 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_28, First):  #45 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, First, 'First', 1)  #45 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut.list(_coconut_match_temp_26[1:])  #45 (line in Coconut source)
                                if _coconut_match_temp_29 is not None:  #45 (line in Coconut source)
                                    _coconut_match_set_name_xs = _coconut_match_temp_29[0]  #45 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_30  #45 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                        _coconut_match_check_0 = True  #45 (line in Coconut source)
                    if _coconut_match_check_0:  #45 (line in Coconut source)
                        left = _coconut_match_set_name_left  #45 (line in Coconut source)
                        right = _coconut_match_set_name_right  #45 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #45 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #45 (line in Coconut source)
                        done = _coconut_match_set_name_done  #45 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #45 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _operations:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #45 (line in Coconut source)

                        try:  #46 (line in Coconut source)
                            _coconut_tre_check_0 = _operations is _coconut_recursive_func_0  #46 (line in Coconut source)
                        except _coconut.NameError:  #46 (line in Coconut source)
                            _coconut_tre_check_0 = False  #46 (line in Coconut source)
                        if _coconut_tre_check_0:  #46 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(left + len(xs), right, rest, done + [Deletion(_range(left, xs), right - 1),])  #46 (line in Coconut source)
                            continue  #46 (line in Coconut source)
                        else:  #46 (line in Coconut source)
                            return _coconut_tail_call_of(_operations)(left + len(xs), right, rest, done + [Deletion(_range(left, xs), right - 1),])  #46 (line in Coconut source)




            if _coconut_match_check_0 is False:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _operations:', _coconut_match_args)  #34 (line in Coconut source)
            return None  #34 (line in Coconut source)

    _coconut_recursive_func_0 = _operations  #34 (line in Coconut source)



@_coconut_tco  #49 (line in Coconut source)
def _change(left: int, right: int, xs: T.List[str], ys: T.List[str], rest: T.List[Diff[T.List[str]]], done: T.List[DiffOperation[LineRange]],) -> T.List[DiffOperation[LineRange]]:  #49 (line in Coconut source)
    return _coconut_tail_call_of(_operations)(left + len(xs), right + len(ys), rest, done + [Change(_range(left, xs), _range(right, ys)),])  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change)  #49 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def diffToLineRanges(diffs: _coconut.typing.Iterable[Diff[T.List[str]]]) -> T.List[DiffOperation[LineRange]]:  #60 (line in Coconut source)
    """
    diffToLineRanges :: [Diff [String]] -> [DiffOperation LineRange]
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(_operations)(1, 1, list(diffs), [])  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffToLineRanges)  #60 (line in Coconut source)


if TYPE_CHECKING:  #67 (line in Coconut source)
    def _shown_range(numbers: (_coconut.typing.Tuple[int, int])) -> str:  #67 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    @_coconut_match_params('1 numbers', {"numbers": '(_coconut.typing.Tuple[int, int])', "return": 'str'})  #67 (line in Coconut source)
    def _shown_range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        if TYPE_CHECKING:  #67 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #67 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        if not _coconut_match_check_1:  #69 (line in Coconut source)
            if TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #69 (line in Coconut source)
                start = _coconut_sentinel  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #69 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 2):  #69 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_31[0]  #69 (line in Coconut source)
                    start = _coconut_match_set_name_start  #69 (line in Coconut source)
                    if _coconut_match_temp_31[1] == start:  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_1 = True  #69 (line in Coconut source)
            if _coconut_match_check_1:  #69 (line in Coconut source)
                start = _coconut_match_set_name_start  #69 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #69 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shown_range:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)

                return str(start)  #69 (line in Coconut source)

        if not _coconut_match_check_1:  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #70 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #70 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #70 (line in Coconut source)
                start = _coconut_sentinel  #70 (line in Coconut source)
                end = _coconut_sentinel  #70 (line in Coconut source)
            if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #70 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2):  #70 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_32[0]  #70 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_32[1]  #70 (line in Coconut source)
                    if not _coconut_match_kwargs:  #70 (line in Coconut source)
                        _coconut_match_check_1 = True  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                start = _coconut_match_set_name_start  #70 (line in Coconut source)
                end = _coconut_match_set_name_end  #70 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #70 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shown_range:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #70 (line in Coconut source)

                return "{_coconut_format_0},{_coconut_format_1}".format(_coconut_format_0=(start), _coconut_format_1=(end))  #70 (line in Coconut source)



        if _coconut_match_check_1 is False:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_range:', _coconut_match_args)  #67 (line in Coconut source)




def _shown_lines(mark: str, lines: _coconut.typing.Sequence[str]) -> T.List[str]:  #73 (line in Coconut source)
    return ["{_coconut_format_0} {_coconut_format_1}".format(_coconut_format_0=(mark), _coconut_format_1=(line)) for line in lines]  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_lines)  #73 (line in Coconut source)


if TYPE_CHECKING:  #76 (line in Coconut source)
    def _shown_operation(op: DiffOperation[LineRange]) -> T.List[str]:  #76 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #76 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(op: DiffOperation[LineRange]) -> None:  #76 (line in Coconut source)
        if _coconut.isinstance(op, Deletion):  #76 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = op[0]  #76 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, LineRange):  #76 (line in Coconut source)
                pass  #76 (line in Coconut source)
            else:  #76 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #76 (line in Coconut source)
        elif _coconut.isinstance(op, Addition):  #76 (line in Coconut source)
            _coconut_exhaustiveness_field_1 = op[0]  #76 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_1, LineRange):  #76 (line in Coconut source)
                pass  #76 (line in Coconut source)
            else:  #76 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #76 (line in Coconut source)
        elif _coconut.isinstance(op, Change):  #76 (line in Coconut source)
            _coconut_exhaustiveness_field_2 = op[0]  #76 (line in Coconut source)
            _coconut_exhaustiveness_field_3 = op[1]  #76 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_2, LineRange):  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, LineRange):  #76 (line in Coconut source)
                    pass  #76 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #76 (line in Coconut source)
            else:  #76 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #76 (line in Coconut source)
        else:  #76 (line in Coconut source)
            _coconut.match_must_be_total(op)  #76 (line in Coconut source)

else:  #76 (line in Coconut source)
    @_coconut_match_params('1 op', {"op": 'DiffOperation[LineRange]', "return": 'T.List[str]'})  #76 (line in Coconut source)
    def _shown_operation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #76 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not _coconut_match_check_2:  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_sentinel  #78 (line in Coconut source)
                numbers = _coconut_sentinel  #78 (line in Coconut source)
                contents = _coconut_sentinel  #78 (line in Coconut source)
                line = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Deletion):  #78 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Deletion and _coconut.len(_coconut_match_temp_33) == 2 else _coconut_match_data_fields(_coconut_match_temp_33, Deletion, 'Deletion', 2)  #78 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #78 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34[0]  #78 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_34[1]  #78 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_35, LineRange):  #78 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is LineRange and _coconut.len(_coconut_match_temp_35) == 2 else _coconut_match_data_fields(_coconut_match_temp_35, LineRange, 'LineRange', 2)  #78 (line in Coconut source)
                            if _coconut_match_temp_36 is not None:  #78 (line in Coconut source)
                                _coconut_match_set_name_numbers = _coconut_match_temp_36[0]  #78 (line in Coconut source)
                                _coconut_match_set_name_contents = _coconut_match_temp_36[1]  #78 (line in Coconut source)
                                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                    _coconut_match_check_2 = True  #78 (line in Coconut source)
            if _coconut_match_check_2:  #78 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #78 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #78 (line in Coconut source)
                line = _coconut_match_set_name_line  #78 (line in Coconut source)

                return ["{_coconut_format_0}d{_coconut_format_1}".format(_coconut_format_0=(_shown_range(numbers)), _coconut_format_1=(line)),] + _shown_lines("<", contents)  #79 (line in Coconut source)

        if not _coconut_match_check_2:  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_sentinel  #80 (line in Coconut source)
                numbers = _coconut_sentinel  #80 (line in Coconut source)
                contents = _coconut_sentinel  #80 (line in Coconut source)
                line = _coconut_sentinel  #80 (line in Coconut source)
            if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Addition):  #80 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Addition and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, Addition, 'Addition', 2)  #80 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #80 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38[0]  #80 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_38[1]  #80 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_39, LineRange):  #80 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is LineRange and _coconut.len(_coconut_match_temp_39) == 2 else _coconut_match_data_fields(_coconut_match_temp_39, LineRange, 'LineRange', 2)  #80 (line in Coconut source)
                            if _coconut_match_temp_40 is not None:  #80 (line in Coconut source)
                                _coconut_match_set_name_numbers = _coconut_match_temp_40[0]  #80 (line in Coconut source)
                                _coconut_match_set_name_contents = _coconut_match_temp_40[1]  #80 (line in Coconut source)
                                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                    _coconut_match_check_2 = True  #80 (line in Coconut source)
            if _coconut_match_check_2:  #80 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #80 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #80 (line in Coconut source)
                line = _coconut_match_set_name_line  #80 (line in Coconut source)

                return ["{_coconut_format_0}a{_coconut_format_1}".format(_coconut_format_0=(line), _coconut_format_1=(_shown_range(numbers))),] + _shown_lines(">", contents)  #81 (line in Coconut source)

        if not _coconut_match_check_2:  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #82 (line in Coconut source)
                _coconut_match_set_name_olds = _coconut_sentinel  #82 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #82 (line in Coconut source)
                _coconut_match_set_name_news = _coconut_sentinel  #82 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_sentinel  #82 (line in Coconut source)
                olds = _coconut_sentinel  #82 (line in Coconut source)
                old = _coconut_sentinel  #82 (line in Coconut source)
                news = _coconut_sentinel  #82 (line in Coconut source)
                new = _coconut_sentinel  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Change):  #82 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Change and _coconut.len(_coconut_match_temp_41) == 2 else _coconut_match_data_fields(_coconut_match_temp_41, Change, 'Change', 2)  #82 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #82 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_42[0]  #82 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_42[1]  #82 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_43, LineRange)) and (_coconut.isinstance(_coconut_match_temp_44, LineRange)):  #82 (line in Coconut source)
                            _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is LineRange and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, LineRange, 'LineRange', 2)  #82 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is LineRange and _coconut.len(_coconut_match_temp_44) == 2 else _coconut_match_data_fields(_coconut_match_temp_44, LineRange, 'LineRange', 2)  #82 (line in Coconut source)
                            if (_coconut_match_temp_45 is not None) and (_coconut_match_temp_46 is not None):  #82 (line in Coconut source)
                                _coconut_match_set_name_olds = _coconut_match_temp_45[0]  #82 (line in Coconut source)
                                _coconut_match_set_name_old = _coconut_match_temp_45[1]  #82 (line in Coconut source)
                                _coconut_match_set_name_news = _coconut_match_temp_46[0]  #82 (line in Coconut source)
                                _coconut_match_set_name_new = _coconut_match_temp_46[1]  #82 (line in Coconut source)
                                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                    _coconut_match_check_2 = True  #82 (line in Coconut source)
            if _coconut_match_check_2:  #82 (line in Coconut source)
                olds = _coconut_match_set_name_olds  #82 (line in Coconut source)
                old = _coconut_match_set_name_old  #82 (line in Coconut source)
                news = _coconut_match_set_name_news  #82 (line in Coconut source)
                new = _coconut_match_set_name_new  #82 (line in Coconut source)

                return ["{_coconut_format_0}c{_coconut_format_1}".format(_coconut_format_0=(_shown_range(olds)), _coconut_format_1=(_shown_range(news))),] + _shown_lines("<", old) + ["---",] + _shown_lines(">", new)  #83 (line in Coconut source)



        if _coconut_match_check_2 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_operation:', _coconut_match_args)  #76 (line in Coconut source)




def prettyDiffs(ops: _coconut.typing.Iterable[DiffOperation[LineRange]]) -> str:  #86 (line in Coconut source)
    """
    prettyDiffs :: [DiffOperation LineRange] -> Doc
    -- (a str here)
    """  #90 (line in Coconut source)
    return "\n".join((line for op in ops for line in _shown_operation(op)))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyDiffs)  #86 (line in Coconut source)


def ppDiff(diffs: _coconut.typing.Iterable[Diff[T.List[str]]]) -> str:  #94 (line in Coconut source)
    """
    ppDiff :: [Diff [String]] -> String
    -- what the diff command would print
    """  #98 (line in Coconut source)
    return prettyDiffs(diffToLineRanges(diffs)) + "\n"  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppDiff)  #94 (line in Coconut source)


_header = _re.compile(r"(\d+)(?:,(\d+))?([adc])(\d+)(?:,(\d+))?")  #102 (line in Coconut source)


def _spanned(mark: str, lines: _coconut.typing.Sequence[str]) -> (_coconut.typing.Tuple[T.List[str], _coconut.typing.Sequence[str]]):  #105 (line in Coconut source)
    """The contents of the lines at the start that have mark, and the other lines."""  #106 (line in Coconut source)
    _coconut_where_n_0 = next((i for i, line in enumerate(lines) if not line.startswith(mark)), len(lines))  #108 (line in Coconut source)


    return ([line[2:] for line in lines[:_coconut_where_n_0]], lines[_coconut_where_n_0:])  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spanned)  #105 (line in Coconut source)


def _parse_operation(op: T.Any, rest: _coconut.typing.Sequence[str]) -> (_coconut.typing.Tuple[T.List[DiffOperation[LineRange]], _coconut.typing.Sequence[str]]):  #111 (line in Coconut source)
    """The operation that a header and the lines after it say, and the lines after those."""  #112 (line in Coconut source)
    start, end, kind, start2, end2 = op.groups()  #113 (line in Coconut source)
    left = (int(start), int(end or start))  #114 (line in Coconut source)
    right = (int(start2), int(end2 or start2))  #115 (line in Coconut source)
    olds, after_olds = _spanned("<", rest)  #116 (line in Coconut source)
    news, after_news = _spanned(">", after_olds[1:] if kind == "c" else rest)  #117 (line in Coconut source)
    _coconut_case_match_to_0 = kind  #118 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #119 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #119 (line in Coconut source)
    if _coconut_case_match_to_0 == "d":  #119 (line in Coconut source)
        _coconut_case_match_check_0 = True  #119 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
        return ([Deletion(LineRange(left, olds), right[0]),], after_olds)  #120 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #121 (line in Coconut source)
        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #121 (line in Coconut source)
        if _coconut_case_match_to_0 == "a":  #121 (line in Coconut source)
            _coconut_case_match_check_0 = True  #121 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #121 (line in Coconut source)
            return ([Addition(LineRange(right, news), left[0]),], after_news)  #122 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #123 (line in Coconut source)
        if TYPE_CHECKING:  #123 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #123 (line in Coconut source)
        _coconut_case_match_check_0 = True  #123 (line in Coconut source)
        if _coconut_case_match_check_0 and not (after_olds and after_olds[0] == "---"):  #123 (line in Coconut source)
            _coconut_case_match_check_0 = False  #123 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                assert after_olds and after_olds[0] == "---"  #123 (line in Coconut source)
            return ([Change(LineRange(left, olds), LineRange(right, news)),], after_news)  #124 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #125 (line in Coconut source)
        return ([], after_olds)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_operation)  #111 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _parse_diffs(lines: _coconut.typing.Sequence[str], done: T.List[DiffOperation[LineRange]]) -> T.List[DiffOperation[LineRange]]:  #129 (line in Coconut source)
    while True:  #129 (line in Coconut source)
        if not lines:  #130 (line in Coconut source)
            return done  #131 (line in Coconut source)
        op = _header.match(lines[0])  #132 (line in Coconut source)
        if op is None:  #133 (line in Coconut source)
            try:  #134 (line in Coconut source)
                _coconut_tre_check_0 = _parse_diffs is _coconut_recursive_func_1  #134 (line in Coconut source)
            except _coconut.NameError:  #134 (line in Coconut source)
                _coconut_tre_check_0 = False  #134 (line in Coconut source)
            if _coconut_tre_check_0:  #134 (line in Coconut source)
                (lines, done,) = (lines[1:], done,)  #134 (line in Coconut source)
                continue  #134 (line in Coconut source)
            else:  #134 (line in Coconut source)
                return _coconut_tail_call_of(_parse_diffs)(lines[1:], done)  #134 (line in Coconut source)

        ops, rest = _parse_operation(op, lines[1:])  #135 (line in Coconut source)
        try:  #136 (line in Coconut source)
            _coconut_tre_check_0 = _parse_diffs is _coconut_recursive_func_1  #136 (line in Coconut source)
        except _coconut.NameError:  #136 (line in Coconut source)
            _coconut_tre_check_0 = False  #136 (line in Coconut source)
        if _coconut_tre_check_0:  #136 (line in Coconut source)
            (lines, done,) = (rest, done + ops,)  #136 (line in Coconut source)
            continue  #136 (line in Coconut source)
        else:  #136 (line in Coconut source)
            return _coconut_tail_call_of(_parse_diffs)(rest, done + ops)  #136 (line in Coconut source)
        return None  #129 (line in Coconut source)


_coconut_recursive_func_1 = _parse_diffs  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_diffs)  #129 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def parsePrettyDiffs(text: str) -> T.List[DiffOperation[LineRange]]:  #139 (line in Coconut source)
    """
    parsePrettyDiffs :: String -> [DiffOperation LineRange]
    -- reads what ppDiff writes, skipping lines that it doesn't understand
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(_parse_diffs)(text.splitlines(), [])  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsePrettyDiffs)  #139 (line in Coconut source)


__all__ = ["LineRange", "DiffOperation", "Deletion", "Addition", "Change", "diffToLineRanges", "prettyDiffs", "ppDiff", "parsePrettyDiffs"]  #147 (line in Coconut source)
