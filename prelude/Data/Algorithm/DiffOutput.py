#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x37c8a0b7

# Compiled with Coconut version 3.4.0-post_dev144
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
import re as _re  #9 (line in Coconut source)

from prelude.Data.Algorithm.Diff import Diff  #11 (line in Coconut source)
from prelude.Data.Algorithm.Diff import First  #11 (line in Coconut source)
from prelude.Data.Algorithm.Diff import Second  #11 (line in Coconut source)
from prelude.Data.Algorithm.Diff import Both  #11 (line in Coconut source)


class LineRange(_coconut.NamedTuple("LineRange", [("lrNumbers", '(_coconut.typing.Tuple[int, int])'), ("lrContents", 'T.List[str]')])):  #14 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_DiffOperation = _coconut.class_named(_coconut_py_str('DiffOperation'))(_coconut_union_DiffOperation)  #21 (line in Coconut source)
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
    class _coconut_data_fields_Deletion(_coconut.NamedTuple("Deletion", [("left", '_coconut_typevar_A_0'), ("line", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        left: _coconut_typevar_A_0  #25 (line in Coconut source)
        line: int  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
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
    class _coconut_data_fields_Addition(_coconut.NamedTuple("Addition", [("right", '_coconut_typevar_A_0'), ("line", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #26 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        right: _coconut_typevar_A_0  #26 (line in Coconut source)
        line: int  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #26 (line in Coconut source)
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
    class _coconut_data_fields_Change(_coconut.NamedTuple("Change", [("left", '_coconut_typevar_A_0'), ("right", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #27 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        left: _coconut_typevar_A_0  #27 (line in Coconut source)
        right: _coconut_typevar_A_0  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #27 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    DiffOperation: _coconut.typing.TypeAlias = _coconut.typing.Union[Deletion[_coconut_typevar_A_0], Addition[_coconut_typevar_A_0], Change[_coconut_typevar_A_0]]  #21 (line in Coconut source)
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

        _coconut_case_fields_0 = _coconut_match_fields(None, Both, 'Both', 2)  # type: _coconut_matched_fields  #45 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, First, 'First', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Second, 'Second', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Second, 'Second', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, First, 'First', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Second, 'Second', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, First, 'First', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((diffs,)))  #44 (line in Coconut source)
        if _coconut.isinstance(diffs, _coconut.abc.Sequence) and _coconut.len(diffs) == 0:  #44 (line in Coconut source)
            return done  #44 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((diffs,)))  #45 (line in Coconut source)
        if _coconut.isinstance(diffs, _coconut.abc.Sequence) and _coconut.len(diffs) >= 1 and _coconut.bool():  #45 (line in Coconut source)
            _coconut_case_item_0 = diffs[0]  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Both)  #45 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.data_fields_tuple(_coconut.fields_of(Both)(_coconut_case_item_0))[0]  #45 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(diffs)[1:]  #45 (line in Coconut source)
            return _operations(  #45 (line in Coconut source)
                left + len(_coconut_case_xs_0), right + len(_coconut_case_xs_0), _coconut_case_rest_0, done)  #46 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((diffs,)))  #48 (line in Coconut source)
        if _coconut.isinstance(diffs, _coconut.abc.Sequence) and _coconut.len(diffs) >= 2 and _coconut.bool():  #48 (line in Coconut source)
            _coconut_case_item_1 = diffs[0]  # pyright: ignore[reportGeneralTypeIssues]  #48 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, First)  #51 (line in Coconut source)
            _coconut_case_item_2 = diffs[1]  # pyright: ignore[reportGeneralTypeIssues]  #48 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Second)  #51 (line in Coconut source)
            _coconut_case_xs_1 = _coconut.data_fields_tuple(_coconut.fields_of(First)(_coconut_case_item_1))[0]  #51 (line in Coconut source)
            _coconut_case_ys_0 = _coconut.data_fields_tuple(_coconut.fields_of(Second)(_coconut_case_item_2))[0]  #51 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(diffs)[2:]  #53 (line in Coconut source)
            return _change(left, right, _coconut_case_xs_1, _coconut_case_ys_0, _coconut_case_rest_1, done)  #53 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((diffs,)))  #54 (line in Coconut source)
        if _coconut.isinstance(diffs, _coconut.abc.Sequence) and _coconut.len(diffs) >= 2 and _coconut.bool():  #54 (line in Coconut source)
            _coconut_case_item_3 = diffs[0]  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Second)  #57 (line in Coconut source)
            _coconut_case_item_4 = diffs[1]  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, First)  #57 (line in Coconut source)
            _coconut_case_ys_1 = _coconut.data_fields_tuple(_coconut.fields_of(Second)(_coconut_case_item_3))[0]  #57 (line in Coconut source)
            _coconut_case_xs_2 = _coconut.data_fields_tuple(_coconut.fields_of(First)(_coconut_case_item_4))[0]  #57 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.list(diffs)[2:]  #59 (line in Coconut source)
            return _change(left, right, _coconut_case_xs_2, _coconut_case_ys_1, _coconut_case_rest_2, done)  #59 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((diffs,)))  #60 (line in Coconut source)
        if _coconut.isinstance(diffs, _coconut.abc.Sequence) and _coconut.len(diffs) >= 1 and _coconut.bool():  #60 (line in Coconut source)
            _coconut_case_item_5 = diffs[0]  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Second)  #60 (line in Coconut source)
            _coconut_case_ys_2 = _coconut.data_fields_tuple(_coconut.fields_of(Second)(_coconut_case_item_5))[0]  #60 (line in Coconut source)
            _coconut_case_rest_3 = _coconut.list(diffs)[1:]  #60 (line in Coconut source)
            return _operations(  #61 (line in Coconut source)
                left, right + len(_coconut_case_ys_2), _coconut_case_rest_3, done + [Addition(_range(right, _coconut_case_ys_2), left - 1),])  #62 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((diffs,)))  #64 (line in Coconut source)
        if _coconut.isinstance(diffs, _coconut.abc.Sequence) and _coconut.len(diffs) >= 1 and _coconut.bool():  #64 (line in Coconut source)
            _coconut_case_item_6 = diffs[0]  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, First)  #64 (line in Coconut source)
            _coconut_case_xs_3 = _coconut.data_fields_tuple(_coconut.fields_of(First)(_coconut_case_item_6))[0]  #64 (line in Coconut source)
            _coconut_case_rest_4 = _coconut.list(diffs)[1:]  #64 (line in Coconut source)
            return _operations(  #65 (line in Coconut source)
                left + len(_coconut_case_xs_3), right, _coconut_case_rest_4, done + [Deletion(_range(left, _coconut_case_xs_3), right - 1),])  #66 (line in Coconut source)


        raise _coconut.NotImplementedError  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    @_coconut_match_params('3 left, right, diffs, done', {"left": 'int', "right": 'int', "diffs": 'T.List[Diff[T.List[str]]]', "done": 'T.List[DiffOperation[LineRange]]', "return": 'T.List[DiffOperation[LineRange]]'})  #34 (line in Coconut source)
    def _operations(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)
        """The operations that some differences make, starting at a line of each file."""  #34 (line in Coconut source)
        while True:  #34 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
            if not TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #34 (line in Coconut source)
            if not _coconut_match_check_0:  #44 (line in Coconut source)
                if not TYPE_CHECKING:  #44 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[2]) if (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)) else -1) if 3 <= _coconut_match_args_len <= 4 else -1  #44 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #44 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[2]  #44 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #44 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0):  #44 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_3  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_0 = True  #44 (line in Coconut source)
                    if _coconut_match_check_0:  #44 (line in Coconut source)
                        done = _coconut_match_set_name_done  #44 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #44 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, [], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #44 (line in Coconut source)

                        return done  #44 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #45 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("left" not in _coconut_match_kwargs) and ("right" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_args[0]  #45 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_args[1]  #45 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[2]  #45 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #45 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) >= 1):  #45 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_4[0]  #45 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_5  #45 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, Both if TYPE_CHECKING or _coconut_type(Both) is _coconut_type else _coconut_checkable(Both)):  #45 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Both, 'Both', 2)  # type: _coconut_matched_fields  #45 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut.list(_coconut_match_temp_4)[1:]  #45 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #45 (line in Coconut source)
                                    _coconut_match_set_name_xs = _coconut_match_temp_7[0]  #45 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_8  #45 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                        _coconut_match_check_0 = True  #45 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #45 (line in Coconut source)
                                    _coconut_match_check_0 = None  #45 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_6, Both, 'Both', 2, ())  #45 (line in Coconut source)
                    if _coconut_match_check_0:  #45 (line in Coconut source)
                        left = _coconut_match_set_name_left  #45 (line in Coconut source)
                        right = _coconut_match_set_name_right  #45 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #45 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #45 (line in Coconut source)
                        done = _coconut_match_set_name_done  #45 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #45 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(left, right, [Both(xs, _)] + rest, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #45 (line in Coconut source)

                        try:  #45 (line in Coconut source)
                            _coconut_tre_check_0 = _operations is _coconut_recursive_func_0  #45 (line in Coconut source)
                        except _coconut.NameError:  #45 (line in Coconut source)
                            _coconut_tre_check_0 = False  #45 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #45 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #45 (line in Coconut source)
                                left + len(xs), right + len(xs), rest, done,), {}  #46 (line in Coconut source)
                            continue  #45 (line in Coconut source)
                        else:  #45 (line in Coconut source)
                            return _coconut_tail_call_of(_operations)(  #45 (line in Coconut source)
                                left + len(xs), right + len(xs), rest, done)  #46 (line in Coconut source)


            if not _coconut_match_check_0:  #48 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 2:  #48 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("left" not in _coconut_match_kwargs) and ("right" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_args[0]  #48 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_args[1]  #48 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[2]  #48 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #48 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) >= 2):  #48 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_9[0]  #48 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_9[1]  #48 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_10  #48 (line in Coconut source)
                            if (  #48 (line in Coconut source)
                                _coconut.isinstance(_coconut_match_temp_11, First if TYPE_CHECKING or _coconut_type(First) is _coconut_type else _coconut_checkable(First))) and (_coconut.isinstance(_coconut_match_temp_12, Second if TYPE_CHECKING or _coconut_type(Second) is _coconut_type else _coconut_checkable(Second))):  #51 (line in Coconut source)
                                _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_11, First, 'First', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Second, 'Second', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut.list(_coconut_match_temp_9)[2:]  #48 (line in Coconut source)
                                if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_13 is not None):  #48 (line in Coconut source)
                                    _coconut_match_set_name_xs = _coconut_match_temp_1[0]  #48 (line in Coconut source)
                                    _coconut_match_set_name_ys = _coconut_match_temp_13[0]  #48 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_14  #48 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                        _coconut_match_check_0 = True  #48 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #48 (line in Coconut source)
                                    _coconut_match_check_0 = None  #48 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_11, First, 'First', 1, ())  #48 (line in Coconut source)
                    if _coconut_match_check_0:  #48 (line in Coconut source)
                        left = _coconut_match_set_name_left  #48 (line in Coconut source)
                        right = _coconut_match_set_name_right  #48 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #48 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #48 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #48 (line in Coconut source)
                        done = _coconut_match_set_name_done  #48 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #48 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(left, right, [First(xs), Second(ys)] + rest, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #48 (line in Coconut source)

                        return _coconut_tail_call_of(_change)(left, right, xs, ys, rest, done)  #53 (line in Coconut source)

            if not _coconut_match_check_0:  #54 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 2:  #54 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("left" not in _coconut_match_kwargs) and ("right" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_args[0]  #54 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_args[1]  #54 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[2]  #54 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #54 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) >= 2):  #54 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_15[0]  #54 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_15[1]  #54 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_16  #54 (line in Coconut source)
                            if (  #54 (line in Coconut source)
                                _coconut.isinstance(_coconut_match_temp_17, Second if TYPE_CHECKING or _coconut_type(Second) is _coconut_type else _coconut_checkable(Second))) and (_coconut.isinstance(_coconut_match_temp_18, First if TYPE_CHECKING or _coconut_type(First) is _coconut_type else _coconut_checkable(First))):  #57 (line in Coconut source)
                                _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_17, Second, 'Second', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, First, 'First', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut.list(_coconut_match_temp_15)[2:]  #54 (line in Coconut source)
                                if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_19 is not None):  #54 (line in Coconut source)
                                    _coconut_match_set_name_ys = _coconut_match_temp_0[0]  #54 (line in Coconut source)
                                    _coconut_match_set_name_xs = _coconut_match_temp_19[0]  #54 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_20  #54 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                        _coconut_match_check_0 = True  #54 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #54 (line in Coconut source)
                                    _coconut_match_check_0 = None  #54 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_17, Second, 'Second', 1, ())  #54 (line in Coconut source)
                    if _coconut_match_check_0:  #54 (line in Coconut source)
                        left = _coconut_match_set_name_left  #54 (line in Coconut source)
                        right = _coconut_match_set_name_right  #54 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #54 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #54 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #54 (line in Coconut source)
                        done = _coconut_match_set_name_done  #54 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #54 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(left, right, [Second(ys), First(xs)] + rest, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)

                        return _coconut_tail_call_of(_change)(left, right, xs, ys, rest, done)  #59 (line in Coconut source)

            if not _coconut_match_check_0:  #60 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #60 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("left" not in _coconut_match_kwargs) and ("right" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_args[0]  #60 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_args[1]  #60 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[2]  #60 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #60 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) >= 1):  #60 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_21[0]  #60 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_22  #60 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_23 or _coconut.isinstance(_coconut_match_temp_23, Second if TYPE_CHECKING or _coconut_type(Second) is _coconut_type else _coconut_checkable(Second))):  #60 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Second, 'Second', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_23 else _coconut_match_temp_23  # type: _coconut_matched_fields  #60 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut.list(_coconut_match_temp_21)[1:]  #60 (line in Coconut source)
                                if _coconut_match_temp_24 is not None:  #60 (line in Coconut source)
                                    _coconut_match_set_name_ys = _coconut_match_temp_24[0]  #60 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_25  #60 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                        _coconut_match_check_0 = True  #60 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #60 (line in Coconut source)
                                    _coconut_match_check_0 = None  #60 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_23, Second, 'Second', 1, ())  #60 (line in Coconut source)
                    if _coconut_match_check_0:  #60 (line in Coconut source)
                        left = _coconut_match_set_name_left  #60 (line in Coconut source)
                        right = _coconut_match_set_name_right  #60 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #60 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #60 (line in Coconut source)
                        done = _coconut_match_set_name_done  #60 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #60 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(left, right, [Second(ys)] + rest, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)

                        try:  #61 (line in Coconut source)
                            _coconut_tre_check_0 = _operations is _coconut_recursive_func_0  #61 (line in Coconut source)
                        except _coconut.NameError:  #61 (line in Coconut source)
                            _coconut_tre_check_0 = False  #61 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #61 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #61 (line in Coconut source)
                                left, right + len(ys), rest, done + [Addition(_range(right, ys), left - 1),],), {}  #62 (line in Coconut source)
                            continue  #61 (line in Coconut source)
                        else:  #61 (line in Coconut source)
                            return _coconut_tail_call_of(_operations)(  #61 (line in Coconut source)
                                left, right + len(ys), rest, done + [Addition(_range(right, ys), left - 1),])  #62 (line in Coconut source)


            if not _coconut_match_check_0:  #64 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #64 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("left" not in _coconut_match_kwargs) and ("right" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_args[0]  #64 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_args[1]  #64 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[2]  #64 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #64 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) >= 1):  #64 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_temp_26[0]  #64 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_27  #64 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_28 or _coconut.isinstance(_coconut_match_temp_28, First if TYPE_CHECKING or _coconut_type(First) is _coconut_type else _coconut_checkable(First))):  #64 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, First, 'First', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_28 else _coconut_match_temp_28  # type: _coconut_matched_fields  #64 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut.list(_coconut_match_temp_26)[1:]  #64 (line in Coconut source)
                                if _coconut_match_temp_29 is not None:  #64 (line in Coconut source)
                                    _coconut_match_set_name_xs = _coconut_match_temp_29[0]  #64 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_30  #64 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                        _coconut_match_check_0 = True  #64 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #64 (line in Coconut source)
                                    _coconut_match_check_0 = None  #64 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_28, First, 'First', 1, ())  #64 (line in Coconut source)
                    if _coconut_match_check_0:  #64 (line in Coconut source)
                        left = _coconut_match_set_name_left  #64 (line in Coconut source)
                        right = _coconut_match_set_name_right  #64 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #64 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #64 (line in Coconut source)
                        done = _coconut_match_set_name_done  #64 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #64 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(left, right, [First(xs)] + rest, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #64 (line in Coconut source)

                        try:  #65 (line in Coconut source)
                            _coconut_tre_check_0 = _operations is _coconut_recursive_func_0  #65 (line in Coconut source)
                        except _coconut.NameError:  #65 (line in Coconut source)
                            _coconut_tre_check_0 = False  #65 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #65 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #65 (line in Coconut source)
                                left + len(xs), right, rest, done + [Deletion(_range(left, xs), right - 1),],), {}  #66 (line in Coconut source)
                            continue  #65 (line in Coconut source)
                        else:  #65 (line in Coconut source)
                            return _coconut_tail_call_of(_operations)(  #65 (line in Coconut source)
                                left + len(xs), right, rest, done + [Deletion(_range(left, xs), right - 1),])  #66 (line in Coconut source)




            if not _coconut_match_check_0:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _operations', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #34 (line in Coconut source)
            return None  #34 (line in Coconut source)

    _coconut_recursive_func_0 = _operations  #34 (line in Coconut source)



@_coconut_tco  #70 (line in Coconut source)
def _change(  #70 (line in Coconut source)
    left: int,  #71 (line in Coconut source)
    right: int,  #72 (line in Coconut source)
    xs: T.List[str],  #73 (line in Coconut source)
    ys: T.List[str],  #74 (line in Coconut source)
    rest: T.List[Diff[T.List[str]]],  #75 (line in Coconut source)
    done: T.List[DiffOperation[LineRange]]  #76 (line in Coconut source)
    ) -> T.List[DiffOperation[LineRange]]:  #77 (line in Coconut source)
    return _coconut_tail_call_of(_operations)(  #78 (line in Coconut source)
        left + len(xs),  #79 (line in Coconut source)
        right + len(ys),  #80 (line in Coconut source)
        rest,  #81 (line in Coconut source)
        done + [Change(_range(left, xs), _range(right, ys)),])  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change)  #70 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def diffToLineRanges(diffs: _coconut.typing.Iterable[Diff[T.List[str]]]) -> T.List[DiffOperation[LineRange]]:  #86 (line in Coconut source)
    """
    diffToLineRanges :: [Diff [String]] -> [DiffOperation LineRange]
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(_operations)(1, 1, list(diffs), [])  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffToLineRanges)  #86 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    def _shown_range(numbers: (_coconut.typing.Tuple[int, int])) -> str:  #93 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((numbers,)))  #95 (line in Coconut source)
        _coconut_case_item_7 = numbers  #95 (line in Coconut source)
        if _coconut.bool():  #95 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #95 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #95 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #95 (line in Coconut source)
            _coconut_case_start_0 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #95 (line in Coconut source)
            return str(_coconut_case_start_0)  #95 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((numbers,)))  #96 (line in Coconut source)
        if _coconut.isinstance(numbers, _coconut.abc.Sequence) and _coconut.len(numbers) == 2:  #96 (line in Coconut source)
            _coconut_case_start_1 = numbers[0]  # pyright: ignore[reportGeneralTypeIssues]  #96 (line in Coconut source)
            end = numbers[1]  # pyright: ignore[reportGeneralTypeIssues]  #96 (line in Coconut source)
            return f"{_coconut_case_start_1},{end}"  #96 (line in Coconut source)


        raise _coconut.NotImplementedError  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_match_params('1 numbers', {"numbers": '(_coconut.typing.Tuple[int, int])', "return": 'str'})  #93 (line in Coconut source)
    def _shown_range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        if not _coconut_match_check_1:  #95 (line in Coconut source)
            if not TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #95 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #95 (line in Coconut source)
                if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #95 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 2):  #95 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_31[0]  #95 (line in Coconut source)
                        start = _coconut_match_set_name_start  #95 (line in Coconut source)
                        if _coconut_match_temp_31[1] == start:  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_1 = True  #95 (line in Coconut source)
                if _coconut_match_check_1:  #95 (line in Coconut source)
                    start = _coconut_match_set_name_start  #95 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #95 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((start, ==start))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)

                    return str(start)  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #96 (line in Coconut source)
                if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #96 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 2):  #96 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_32[0]  #96 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_32[1]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
                if _coconut_match_check_1:  #96 (line in Coconut source)
                    start = _coconut_match_set_name_start  #96 (line in Coconut source)
                    end = _coconut_match_set_name_end  #96 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #96 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((start, end))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)

                    return f"{start},{end}"  #96 (line in Coconut source)



        if _coconut_match_check_1 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_range', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




def _shown_lines(mark: str, lines: _coconut.typing.Sequence[str]) -> T.List[str]:  #99 (line in Coconut source)
    return [f"{mark} {line}" for line in lines]  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_lines)  #99 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    def _shown_operation(op: DiffOperation[LineRange]) -> T.List[str]:  #104 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #104 (line in Coconut source)
            if _coconut.isinstance(op, Deletion):  #104 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = op[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, LineRange):  #104 (line in Coconut source)
                    pass  #104 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #104 (line in Coconut source)
            elif _coconut.isinstance(op, Addition):  #104 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = op[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, LineRange):  #104 (line in Coconut source)
                    pass  #104 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #104 (line in Coconut source)
            elif _coconut.isinstance(op, Change):  #104 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = op[0]  #104 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = op[1]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, LineRange):  #104 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_3, LineRange):  #104 (line in Coconut source)
                        pass  #104 (line in Coconut source)
                    else:  #104 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #104 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #104 (line in Coconut source)
            else:  #104 (line in Coconut source)
                _coconut.match_must_be_total(op)  #104 (line in Coconut source)
        if _coconut.isinstance(op, Deletion) and _coconut.isinstance(op.left, LineRange) and _coconut.bool():  #106 (line in Coconut source)
            _coconut_case_numbers_0 = op.left.lrNumbers  #106 (line in Coconut source)
            _coconut_case_contents_0 = op.left.lrContents  #106 (line in Coconut source)
            _coconut_case_line_0 = op.line  #106 (line in Coconut source)
            return [f"{_shown_range(_coconut_case_numbers_0)}d{_coconut_case_line_0}",] + _shown_lines("<", _coconut_case_contents_0)  #107 (line in Coconut source)
        if _coconut.isinstance(op, Addition) and _coconut.isinstance(op.right, LineRange) and _coconut.bool():  #108 (line in Coconut source)
            _coconut_case_numbers_1 = op.right.lrNumbers  #108 (line in Coconut source)
            _coconut_case_contents_1 = op.right.lrContents  #108 (line in Coconut source)
            _coconut_case_line_1 = op.line  #108 (line in Coconut source)
            return [f"{_coconut_case_line_1}a{_shown_range(_coconut_case_numbers_1)}",] + _shown_lines(">", _coconut_case_contents_1)  #109 (line in Coconut source)
        if _coconut.isinstance(op, Change) and _coconut.isinstance(op.left, LineRange) and _coconut.isinstance(op.right, LineRange) and _coconut.bool():  #110 (line in Coconut source)
            olds = op.left.lrNumbers  #110 (line in Coconut source)
            old = op.left.lrContents  #110 (line in Coconut source)
            news = op.right.lrNumbers  #110 (line in Coconut source)
            new = op.right.lrContents  #111 (line in Coconut source)
            return ([f"{_shown_range(olds)}c{_shown_range(news)}",]  #111 (line in Coconut source)
                + _shown_lines("<", old)  #112 (line in Coconut source)
                + ["---",]  #113 (line in Coconut source)
                + _shown_lines(">", new))  #114 (line in Coconut source)


        raise _coconut.NotImplementedError  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    @_coconut_match_params('1 op', {"op": 'DiffOperation[LineRange]', "return": 'T.List[str]'})  #104 (line in Coconut source)
    def _shown_operation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_2:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Deletion):  #106 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Deletion and _coconut.len(_coconut_match_temp_33) == 2 else _coconut_match_data_fields(_coconut_match_temp_33, Deletion, 'Deletion', 2)  #106 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #106 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34[0]  #106 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_34[1]  #106 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_35, LineRange):  #106 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is LineRange and _coconut.len(_coconut_match_temp_35) == 2 else _coconut_match_data_fields(_coconut_match_temp_35, LineRange, 'LineRange', 2)  #106 (line in Coconut source)
                            if _coconut_match_temp_36 is not None:  #106 (line in Coconut source)
                                _coconut_match_set_name_numbers = _coconut_match_temp_36[0]  #106 (line in Coconut source)
                                _coconut_match_set_name_contents = _coconut_match_temp_36[1]  #106 (line in Coconut source)
                                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                    _coconut_match_check_2 = True  #106 (line in Coconut source)
            if _coconut_match_check_2:  #106 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #106 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #106 (line in Coconut source)
                line = _coconut_match_set_name_line  #106 (line in Coconut source)

                return [f"{_shown_range(numbers)}d{line}",] + _shown_lines("<", contents)  #107 (line in Coconut source)

        if not _coconut_match_check_2:  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Addition):  #108 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Addition and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, Addition, 'Addition', 2)  #108 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #108 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38[0]  #108 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_38[1]  #108 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_39, LineRange):  #108 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is LineRange and _coconut.len(_coconut_match_temp_39) == 2 else _coconut_match_data_fields(_coconut_match_temp_39, LineRange, 'LineRange', 2)  #108 (line in Coconut source)
                            if _coconut_match_temp_40 is not None:  #108 (line in Coconut source)
                                _coconut_match_set_name_numbers = _coconut_match_temp_40[0]  #108 (line in Coconut source)
                                _coconut_match_set_name_contents = _coconut_match_temp_40[1]  #108 (line in Coconut source)
                                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                    _coconut_match_check_2 = True  #108 (line in Coconut source)
            if _coconut_match_check_2:  #108 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #108 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #108 (line in Coconut source)
                line = _coconut_match_set_name_line  #108 (line in Coconut source)

                return [f"{line}a{_shown_range(numbers)}",] + _shown_lines(">", contents)  #109 (line in Coconut source)

        if not _coconut_match_check_2:  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Change):  #110 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Change and _coconut.len(_coconut_match_temp_41) == 2 else _coconut_match_data_fields(_coconut_match_temp_41, Change, 'Change', 2)  #110 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #110 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_42[0]  #110 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_42[1]  #110 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_43, LineRange)) and (_coconut.isinstance(_coconut_match_temp_44, LineRange)):  #110 (line in Coconut source)
                            _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is LineRange and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, LineRange, 'LineRange', 2)  #110 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is LineRange and _coconut.len(_coconut_match_temp_44) == 2 else _coconut_match_data_fields(_coconut_match_temp_44, LineRange, 'LineRange', 2)  #110 (line in Coconut source)
                            if (_coconut_match_temp_45 is not None) and (_coconut_match_temp_46 is not None):  #110 (line in Coconut source)
                                _coconut_match_set_name_olds = _coconut_match_temp_45[0]  #110 (line in Coconut source)
                                _coconut_match_set_name_old = _coconut_match_temp_45[1]  #110 (line in Coconut source)
                                _coconut_match_set_name_news = _coconut_match_temp_46[0]  #110 (line in Coconut source)
                                _coconut_match_set_name_new = _coconut_match_temp_46[1]  #110 (line in Coconut source)
                                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                    _coconut_match_check_2 = True  #110 (line in Coconut source)
            if _coconut_match_check_2:  #110 (line in Coconut source)
                olds = _coconut_match_set_name_olds  #110 (line in Coconut source)
                old = _coconut_match_set_name_old  #110 (line in Coconut source)
                news = _coconut_match_set_name_news  #110 (line in Coconut source)
                new = _coconut_match_set_name_new  #110 (line in Coconut source)

                return ([f"{_shown_range(olds)}c{_shown_range(news)}",]  #111 (line in Coconut source)
                    + _shown_lines("<", old)  #112 (line in Coconut source)
                    + ["---",]  #113 (line in Coconut source)
                    + _shown_lines(">", new))  #114 (line in Coconut source)



        if _coconut_match_check_2 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_operation', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




def prettyDiffs(ops: _coconut.typing.Iterable[DiffOperation[LineRange]]) -> str:  #118 (line in Coconut source)
    """
    prettyDiffs :: [DiffOperation LineRange] -> Doc
    -- (a str here)
    """  #122 (line in Coconut source)
    return "\n".join([line for op in ops for line in _shown_operation(op)])  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyDiffs)  #118 (line in Coconut source)


def ppDiff(diffs: _coconut.typing.Iterable[Diff[T.List[str]]]) -> str:  #126 (line in Coconut source)
    """
    ppDiff :: [Diff [String]] -> String
    -- what the diff command would print
    """  #130 (line in Coconut source)
    return prettyDiffs(diffToLineRanges(diffs)) + "\n"  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppDiff)  #126 (line in Coconut source)


_header = _re.compile(r"(\d+)(?:,(\d+))?([adc])(\d+)(?:,(\d+))?")  #134 (line in Coconut source)


def _spanned(mark: str, lines: _coconut.typing.Sequence[str]) -> (_coconut.typing.Tuple[T.List[str], _coconut.typing.Sequence[str]]):  #137 (line in Coconut source)
    """The contents of the lines at the start that have mark, and the other lines."""  #138 (line in Coconut source)
    _coconut_where_n_0 = next(  #140 (line in Coconut source)
        (i for i, line in enumerate(lines) if not line.startswith(mark)), len(lines))  #141 (line in Coconut source)


    return ([line[2:] for line in lines[:_coconut_where_n_0]], lines[_coconut_where_n_0:])  #139 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spanned)  #137 (line in Coconut source)


def _parse_operation(  #145 (line in Coconut source)
    op: T.Any,  #146 (line in Coconut source)
    rest: _coconut.typing.Sequence[str]) -> (  #147 (line in Coconut source)
    _coconut.typing.Tuple[T.List[DiffOperation[LineRange]], _coconut.typing.Sequence[str]]):  #148 (line in Coconut source)
    """The operation that a header and the lines after it say, and the lines after those."""  #149 (line in Coconut source)
    start, end, kind, start2, end2 = op.groups()  #150 (line in Coconut source)
    left = (int(start), int(end or start))  #151 (line in Coconut source)
    right = (int(start2), int(end2 or start2))  #152 (line in Coconut source)
    olds, after_olds = _spanned("<", rest)  #153 (line in Coconut source)
    news, after_news = _spanned(">", after_olds[1:] if kind == "c" else rest)  #154 (line in Coconut source)
    _coconut_case_match_to_0 = kind  #155 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #156 (line in Coconut source)
    if TYPE_CHECKING:  #156 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #156 (line in Coconut source)
    if _coconut_case_match_to_0 == "d":  #156 (line in Coconut source)
        _coconut_case_match_check_0 = True  #156 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #156 (line in Coconut source)
        return ([Deletion(LineRange(left, olds), right[0]),], after_olds)  #157 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #158 (line in Coconut source)
        if TYPE_CHECKING:  #158 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #158 (line in Coconut source)
        if _coconut_case_match_to_0 == "a":  #158 (line in Coconut source)
            _coconut_case_match_check_0 = True  #158 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
            return ([Addition(LineRange(right, news), left[0]),], after_news)  #159 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
        _coconut_case_match_check_0 = True  #160 (line in Coconut source)
        if _coconut_case_match_check_0 and not (after_olds and after_olds[0] == "---"):  #160 (line in Coconut source)
            _coconut_case_match_check_0 = False  #160 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                assert after_olds and after_olds[0] == "---"  #160 (line in Coconut source)
            return ([Change(LineRange(left, olds), LineRange(right, news)),], after_news)  #161 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
        return ([], after_olds)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_operation)  #145 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _parse_diffs(  #166 (line in Coconut source)
    lines: _coconut.typing.Sequence[str],  #167 (line in Coconut source)
    done: T.List[DiffOperation[LineRange]]  #168 (line in Coconut source)
    ) -> T.List[DiffOperation[LineRange]]:  #169 (line in Coconut source)
    while True:  #166 (line in Coconut source)
        if not lines:  #170 (line in Coconut source)
            return done  #171 (line in Coconut source)
        op = _header.match(lines[0])  #172 (line in Coconut source)
        if op is None:  #173 (line in Coconut source)
            try:  #174 (line in Coconut source)
                _coconut_tre_check_0 = _parse_diffs is _coconut_recursive_func_1  #174 (line in Coconut source)
            except _coconut.NameError:  #174 (line in Coconut source)
                _coconut_tre_check_0 = False  #174 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #174 (line in Coconut source)
                (lines, done,) = (lines[1:], done,)  #174 (line in Coconut source)
                continue  #174 (line in Coconut source)
            else:  #174 (line in Coconut source)
                return _coconut_tail_call_of(_parse_diffs)(lines[1:], done)  #174 (line in Coconut source)

        ops, rest = _parse_operation(op, lines[1:])  #175 (line in Coconut source)
        try:  #176 (line in Coconut source)
            _coconut_tre_check_0 = _parse_diffs is _coconut_recursive_func_1  #176 (line in Coconut source)
        except _coconut.NameError:  #176 (line in Coconut source)
            _coconut_tre_check_0 = False  #176 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #176 (line in Coconut source)
            (lines, done,) = (rest, done + ops,)  #176 (line in Coconut source)
            continue  #176 (line in Coconut source)
        else:  #176 (line in Coconut source)
            return _coconut_tail_call_of(_parse_diffs)(rest, done + ops)  #176 (line in Coconut source)
        return None  #166 (line in Coconut source)


_coconut_recursive_func_1 = _parse_diffs  #166 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_diffs)  #166 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def parsePrettyDiffs(text: str) -> T.List[DiffOperation[LineRange]]:  #179 (line in Coconut source)
    """
    parsePrettyDiffs :: String -> [DiffOperation LineRange]
    -- reads what ppDiff writes, skipping lines that it doesn't understand
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(_parse_diffs)(text.splitlines(), [])  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsePrettyDiffs)  #179 (line in Coconut source)


__all__ = [  #187 (line in Coconut source)
    "LineRange",  #188 (line in Coconut source)
    "DiffOperation",  #189 (line in Coconut source)
    "Deletion",  #190 (line in Coconut source)
    "Addition",  #191 (line in Coconut source)
    "Change",  #192 (line in Coconut source)
    "diffToLineRanges",  #193 (line in Coconut source)
    "prettyDiffs",  #194 (line in Coconut source)
    "ppDiff",  #195 (line in Coconut source)
    "parsePrettyDiffs"]  #196 (line in Coconut source)
