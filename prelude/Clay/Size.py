#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x90af41b6

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Clay/Size.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Size (from the clay package): lengths, percentages, and angles. Where a
length is needed, a number can be given instead, which is one of px (or of
percent, for things that are measured in those).

Haskell's @+@, @-@, @*, and @/ are +, -, *, and / here, which CSS works out:
pct(100) - px(20) is calc(100% - 20px).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.Clay.Common import browsers  #12 (line in Coconut source)
from prelude.Clay.Property import cssNumberText  #13 (line in Coconut source)
from prelude.Clay.Property import merge  #13 (line in Coconut source)
from prelude.Clay.Property import Number  #13 (line in Coconut source)
from prelude.Clay.Property import plain  #13 (line in Coconut source)
from prelude.Clay.Property import Value  #13 (line in Coconut source)


class LengthUnit():  #16 (line in Coconut source)
    """What a Size measures: px, em, and so on."""  #17 (line in Coconut source)


class Percentage():  #20 (line in Coconut source)
    """What a Size measures: pct."""  #21 (line in Coconut source)


class Combination():  #24 (line in Coconut source)
    """What a Size measures: a length and a percentage added together."""  #25 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_type_first_Size(_coconut.type_first['Size']): pass  # pyright: ignore[reportMissingTypeArgument]  #28 (line in Coconut source)
class _coconut_union_Size(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    data Size a
    """  #31 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Size[_coconut.typing.Any]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Size[_coconut.typing.Any]]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('SimpleSize', 'SumSize', 'DiffSize', 'MultSize', 'DivSize')  #28 (line in Coconut source)

    @_coconut_tco  #39 (line in Coconut source)
    def __value__(self: _coconut.typing.Union[SimpleSize[_coconut_typevar_A_0], SumSize[_coconut_typevar_A_0], DiffSize[_coconut_typevar_A_0], MultSize[_coconut_typevar_A_0], DivSize[_coconut_typevar_A_0]]) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)
        _coconut_case_match_to_0 = self  #39 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
        if TYPE_CHECKING:  #40 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #40 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #40 (line in Coconut source)
            text = _coconut.unmatched  #40 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, SimpleSize):  #40 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is SimpleSize and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, SimpleSize, 'SimpleSize', 1)  #40 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #40 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_0[0]  #40 (line in Coconut source)
                _coconut_case_match_check_0 = True  #40 (line in Coconut source)
        if _coconut_case_match_check_0:  #40 (line in Coconut source)
            text = _coconut_match_set_name_text  #40 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #40 (line in Coconut source)
            return _coconut_tail_call_of(Value)(text)  #40 (line in Coconut source)
        if TYPE_CHECKING:  #41 (line in Coconut source)
            size = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #41 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_0, SimpleSize)  #41 (line in Coconut source)
        size = _coconut_case_match_to_0  #41 (line in Coconut source)
        return _coconut_tail_call_of(Value)(merge(browsers, "calc" + sizeToText(size)))  #41 (line in Coconut source)


    def __add__(self: _coconut.typing.Union[SimpleSize[_coconut_typevar_A_0], SumSize[_coconut_typevar_A_0], DiffSize[_coconut_typevar_A_0], MultSize[_coconut_typevar_A_0], DivSize[_coconut_typevar_A_0]], other: T.Any) -> Size[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #43 (line in Coconut source)
        return SumSize(self, _length(other))  #43 (line in Coconut source)


    def __radd__(self: _coconut.typing.Union[SimpleSize[_coconut_typevar_A_0], SumSize[_coconut_typevar_A_0], DiffSize[_coconut_typevar_A_0], MultSize[_coconut_typevar_A_0], DivSize[_coconut_typevar_A_0]], other: T.Any) -> Size[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
        return SumSize(_length(other), self)  #45 (line in Coconut source)


    def __sub__(self: _coconut.typing.Union[SimpleSize[_coconut_typevar_A_0], SumSize[_coconut_typevar_A_0], DiffSize[_coconut_typevar_A_0], MultSize[_coconut_typevar_A_0], DivSize[_coconut_typevar_A_0]], other: T.Any) -> Size[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #47 (line in Coconut source)
        return DiffSize(self, _length(other))  #47 (line in Coconut source)


    def __rsub__(self: _coconut.typing.Union[SimpleSize[_coconut_typevar_A_0], SumSize[_coconut_typevar_A_0], DiffSize[_coconut_typevar_A_0], MultSize[_coconut_typevar_A_0], DivSize[_coconut_typevar_A_0]], other: T.Any) -> Size[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #49 (line in Coconut source)
        return DiffSize(_length(other), self)  #49 (line in Coconut source)


    def __mul__(self: _coconut.typing.Union[SimpleSize[_coconut_typevar_A_0], SumSize[_coconut_typevar_A_0], DiffSize[_coconut_typevar_A_0], MultSize[_coconut_typevar_A_0], DivSize[_coconut_typevar_A_0]], times: T.Any) -> Size[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
        return MultSize(times, self)  #51 (line in Coconut source)


    __rmul__ = __mul__  #53 (line in Coconut source)

    def __truediv__(self: _coconut.typing.Union[SimpleSize[_coconut_typevar_A_0], SumSize[_coconut_typevar_A_0], DiffSize[_coconut_typevar_A_0], MultSize[_coconut_typevar_A_0], DivSize[_coconut_typevar_A_0]], by: Number) -> Size[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
        return DivSize(by, self)  #55 (line in Coconut source)


    #: a length or a percentage, or a number of px

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #28 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Size = _coconut.class_named(_coconut_py_str('Size'))(_coconut_union_Size)  #28 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_tuple_SimpleSize(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        pass  #32 (line in Coconut source)
    class _coconut_data_fields_SimpleSize(_coconut_type_first_Size, _coconut_data_tuple_SimpleSize[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __match_args__ = ('text',)  #32 (line in Coconut source)
        def __new__(cls, text: 'str') -> 'SimpleSize[_coconut.typing.Any]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def text(self) -> 'str':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_SimpleSize(_coconut.NamedTuple("SimpleSize", [("text", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class SimpleSize(_coconut_union_Size[_coconut_typevar_A_0], _coconut_data_fields_SimpleSize[_coconut_typevar_A_0], _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('text',)  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        text: str  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #32 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_tuple_SumSize(_coconut.typing.Tuple[_coconut.typing.Union['Size[T.Any]', '_coconut_never_type_Size'], 'Size[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        pass  #33 (line in Coconut source)
    class _coconut_data_fields_SumSize(_coconut_type_first_Size, _coconut_data_tuple_SumSize[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __match_args__ = ('left', 'right')  #33 (line in Coconut source)
        def __new__(cls, left: 'Size[T.Any]', right: 'Size[T.Any]') -> 'SumSize[_coconut.typing.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def left(self) -> 'Size[T.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def right(self) -> 'Size[T.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_SumSize(_coconut.NamedTuple("SumSize", [("left", 'Size[T.Any]'), ("right", 'Size[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class SumSize(_coconut_union_Size[_coconut_typevar_A_0], _coconut_data_fields_SumSize[_coconut_typevar_A_0], _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('left', 'right')  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        left: Size[T.Any]  #33 (line in Coconut source)
        right: Size[T.Any]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #33 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_tuple_DiffSize(_coconut.typing.Tuple[_coconut.typing.Union['Size[T.Any]', '_coconut_never_type_Size'], 'Size[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        pass  #34 (line in Coconut source)
    class _coconut_data_fields_DiffSize(_coconut_type_first_Size, _coconut_data_tuple_DiffSize[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __match_args__ = ('left', 'right')  #34 (line in Coconut source)
        def __new__(cls, left: 'Size[T.Any]', right: 'Size[T.Any]') -> 'DiffSize[_coconut.typing.Any]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def left(self) -> 'Size[T.Any]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def right(self) -> 'Size[T.Any]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_DiffSize(_coconut.NamedTuple("DiffSize", [("left", 'Size[T.Any]'), ("right", 'Size[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class DiffSize(_coconut_union_Size[_coconut_typevar_A_0], _coconut_data_fields_DiffSize[_coconut_typevar_A_0], _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('left', 'right')  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        left: Size[T.Any]  #34 (line in Coconut source)
        right: Size[T.Any]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #34 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_tuple_MultSize(_coconut.typing.Tuple['Number', 'Size[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        pass  #35 (line in Coconut source)
    class _coconut_data_fields_MultSize(_coconut_type_first_Size, _coconut_data_tuple_MultSize[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __match_args__ = ('times', 'size')  #35 (line in Coconut source)
        def __new__(cls, times: 'Number', size: 'Size[_coconut_typevar_A_0]'):  #35 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def times(self) -> 'Number':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def size(self) -> 'Size[_coconut_typevar_A_0]':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    class _coconut_data_fields_MultSize(_coconut.NamedTuple("MultSize", [("times", 'Number'), ("size", 'Size[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __slots__ = ()  #35 (line in Coconut source)
class MultSize(_coconut_union_Size[_coconut_typevar_A_0], _coconut_data_fields_MultSize[_coconut_typevar_A_0], _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('times', 'size')  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        times: Number  #35 (line in Coconut source)
        size: Size[_coconut_typevar_A_0]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (times, size,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('times', 'size'))  #35 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_tuple_DivSize(_coconut.typing.Tuple['Number', 'Size[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        pass  #36 (line in Coconut source)
    class _coconut_data_fields_DivSize(_coconut_type_first_Size, _coconut_data_tuple_DivSize[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('by', 'size')  #36 (line in Coconut source)
        def __new__(cls, by: 'Number', size: 'Size[_coconut_typevar_A_0]'):  #36 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def by(self) -> 'Number':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def size(self) -> 'Size[_coconut_typevar_A_0]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_DivSize(_coconut.NamedTuple("DivSize", [("by", 'Number'), ("size", 'Size[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class DivSize(_coconut_union_Size[_coconut_typevar_A_0], _coconut_data_fields_DivSize[_coconut_typevar_A_0], _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('by', 'size')  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        by: Number  #36 (line in Coconut source)
        size: Size[_coconut_typevar_A_0]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (by, size,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('by', 'size'))  #36 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    _coconut_never_type_Size: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_SimpleSize[_coconut.typing.Any], _coconut_data_tuple_SumSize[_coconut.typing.Any], _coconut_data_tuple_DiffSize[_coconut.typing.Any], _coconut_data_tuple_MultSize[_coconut.typing.Any], _coconut_data_tuple_DivSize[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #28 (line in Coconut source)
    Size: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Size, SimpleSize[_coconut_typevar_A_0], SumSize[_coconut_typevar_A_0], DiffSize[_coconut_typevar_A_0], MultSize[_coconut_typevar_A_0], DivSize[_coconut_typevar_A_0]]  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_Size.__union_variants__ = (SimpleSize, SumSize, DiffSize, MultSize, DivSize)  #28 (line in Coconut source)
    _coconut_union_Size.__union__ = _coconut_union_Size  #28 (line in Coconut source)
    Size = _coconut_union_Size  #28 (line in Coconut source)

if TYPE_CHECKING:  #59 (line in Coconut source)
    Length = _coconut.TypeAliasType("Length", '_coconut.typing.Union[Size[T.Any], Number]')  # type: _coconut.typing.TypeAlias  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    Length = _coconut_type_alias('Length', '_coconut.typing.Union[Size[T.Any], Number]', _coconut.globals())  #59 (line in Coconut source)


#: a percentage, or a number of percent
if TYPE_CHECKING:  #62 (line in Coconut source)
    Percent = _coconut.TypeAliasType("Percent", '_coconut.typing.Union[Size[Percentage], Number]')  # type: _coconut.typing.TypeAlias  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    Percent = _coconut_type_alias('Percent', '_coconut.typing.Union[Size[Percentage], Number]', _coconut.globals())  #62 (line in Coconut source)



if TYPE_CHECKING:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def sizeToText(size: Size[T.Any]) -> str:  #65 (line in Coconut source)
        """
    sizeToText :: Size a -> Text
    """  #65 (line in Coconut source)

        if _coconut.isinstance(size, SimpleSize):  #70 (line in Coconut source)
            text = size.text  #70 (line in Coconut source)
            return text  #70 (line in Coconut source)
        if _coconut.isinstance(size, SumSize):  #71 (line in Coconut source)
            _coconut_case_x_0 = size.left  #71 (line in Coconut source)
            _coconut_case_y_0 = size.right  #71 (line in Coconut source)
            return f"({sizeToText(_coconut_case_x_0)} + {sizeToText(_coconut_case_y_0)})"  #71 (line in Coconut source)
        if _coconut.isinstance(size, DiffSize):  #72 (line in Coconut source)
            _coconut_case_x_1 = size.left  #72 (line in Coconut source)
            _coconut_case_y_1 = size.right  #72 (line in Coconut source)
            return f"({sizeToText(_coconut_case_x_1)} - {sizeToText(_coconut_case_y_1)})"  #72 (line in Coconut source)
        if _coconut.isinstance(size, MultSize):  #73 (line in Coconut source)
            _coconut_case_n_0 = size.times  #73 (line in Coconut source)
            _coconut_case_x_2 = size.size  #73 (line in Coconut source)
            return f"({cssNumberText(_coconut_case_n_0)} * {sizeToText(_coconut_case_x_2)})"  #73 (line in Coconut source)
        if _coconut.isinstance(size, DivSize):  #74 (line in Coconut source)
            _coconut_case_n_1 = size.by  #74 (line in Coconut source)
            _coconut_case_x_3 = size.size  #74 (line in Coconut source)
            return f"({sizeToText(_coconut_case_x_3)} / {cssNumberText(_coconut_case_n_1)})"  #74 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Value, _coconut.typing.cast(Value, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #75 (line in Coconut source)
        if _coconut.is_instance(size, _coconut_case_instance_0):  #75 (line in Coconut source)
            _coconut_case_size_0 = size  #75 (line in Coconut source)
            return plain(_coconut_case_size_0.unValue)  #75 (line in Coconut source)
        _coconut_case_n_2 = size  #76 (line in Coconut source)
        return sizeToText(px(_coconut_case_n_2))  #76 (line in Coconut source)


else:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    @_coconut_match_params('0 size', {"size": 'Size[T.Any]', "return": 'str'})  #65 (line in Coconut source)
    def sizeToText(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)
        """
    sizeToText :: Size a -> Text
    """  #65 (line in Coconut source)
        while True:  #65 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #65 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #65 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #65 (line in Coconut source)
            if not _coconut_match_check_0:  #70 (line in Coconut source)
                if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #70 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, SimpleSize):  #70 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is SimpleSize and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, SimpleSize, 'SimpleSize', 1)  #70 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #70 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_2[0]  #70 (line in Coconut source)
                            if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                _coconut_match_check_0 = True  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)
                    text = _coconut_match_set_name_text  #70 (line in Coconut source)

                    return text  #70 (line in Coconut source)

            if not _coconut_match_check_0:  #71 (line in Coconut source)
                if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #71 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, SumSize):  #71 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is SumSize and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, SumSize, 'SumSize', 2)  #71 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #71 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #71 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_4[1]  #71 (line in Coconut source)
                            if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                _coconut_match_check_0 = True  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)
                    x = _coconut_match_set_name_x  #71 (line in Coconut source)
                    y = _coconut_match_set_name_y  #71 (line in Coconut source)

                    return f"({sizeToText(x)} + {sizeToText(y)})"  #71 (line in Coconut source)

            if not _coconut_match_check_0:  #72 (line in Coconut source)
                if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #72 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, DiffSize):  #72 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is DiffSize and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, DiffSize, 'DiffSize', 2)  #72 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #72 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #72 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_6[1]  #72 (line in Coconut source)
                            if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                _coconut_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    x = _coconut_match_set_name_x  #72 (line in Coconut source)
                    y = _coconut_match_set_name_y  #72 (line in Coconut source)

                    return f"({sizeToText(x)} - {sizeToText(y)})"  #72 (line in Coconut source)

            if not _coconut_match_check_0:  #73 (line in Coconut source)
                if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #73 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, MultSize):  #73 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is MultSize and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, MultSize, 'MultSize', 2)  #73 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #73 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_8[0]  #73 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8[1]  #73 (line in Coconut source)
                            if not _coconut_match_kwargs:  #73 (line in Coconut source)
                                _coconut_match_check_0 = True  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    n = _coconut_match_set_name_n  #73 (line in Coconut source)
                    x = _coconut_match_set_name_x  #73 (line in Coconut source)

                    return f"({cssNumberText(n)} * {sizeToText(x)})"  #73 (line in Coconut source)

            if not _coconut_match_check_0:  #74 (line in Coconut source)
                if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #74 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, DivSize):  #74 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is DivSize and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, DivSize, 'DivSize', 2)  #74 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #74 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_10[0]  #74 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_10[1]  #74 (line in Coconut source)
                            if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                _coconut_match_check_0 = True  #74 (line in Coconut source)
                if _coconut_match_check_0:  #74 (line in Coconut source)
                    n = _coconut_match_set_name_n  #74 (line in Coconut source)
                    x = _coconut_match_set_name_x  #74 (line in Coconut source)

                    return f"({sizeToText(x)} / {cssNumberText(n)})"  #74 (line in Coconut source)

            if not _coconut_match_check_0:  #75 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("size" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("size")  #75 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_11, Value):  #75 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_11  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                if _coconut_match_check_0:  #75 (line in Coconut source)
                    size = _coconut_match_set_name_size  #75 (line in Coconut source)

                    return _coconut_tail_call_of(plain)(size.unValue)  #75 (line in Coconut source)

            if not _coconut_match_check_0:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #76 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #76 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_12  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_0 = True  #76 (line in Coconut source)
                if _coconut_match_check_0:  #76 (line in Coconut source)
                    n = _coconut_match_set_name_n  #76 (line in Coconut source)

                    try:  #76 (line in Coconut source)
                        _coconut_tre_check_0 = sizeToText is _coconut_recursive_func_0  #76 (line in Coconut source)
                    except _coconut.NameError:  #76 (line in Coconut source)
                        _coconut_tre_check_0 = False  #76 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #76 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (px(n),), {}  #76 (line in Coconut source)
                        continue  #76 (line in Coconut source)
                    else:  #76 (line in Coconut source)
                        return _coconut_tail_call_of(sizeToText)(px(n))  #76 (line in Coconut source)




            if _coconut_match_check_0 is False:  #65 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def sizeToText', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)
            return None  #65 (line in Coconut source)

    _coconut_recursive_func_0 = sizeToText  #65 (line in Coconut source)



def _is_size(x: T.Any) -> bool:  #79 (line in Coconut source)
    return (isinstance)(x, (  #79 (line in Coconut source)
        SimpleSize, SumSize, DiffSize, MultSize, DivSize, Value, str))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_size)  #79 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _length(x: T.Any) -> T.Any:  #84 (line in Coconut source)
    if _is_size(x):  #84 (line in Coconut source)
        return x  #84 (line in Coconut source)
    return _coconut_tail_call_of(px)(x)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_length)  #84 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _percent(x: T.Any) -> T.Any:  #87 (line in Coconut source)
    if _is_size(x):  #87 (line in Coconut source)
        return x  #87 (line in Coconut source)
    return _coconut_tail_call_of(pct)(x)  #87 (line in Coconut source)


#: nil :: Size a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_percent)  #87 (line in Coconut source)


nil: Size[T.Any] = SimpleSize("0")  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)


def unitless(n: Number) -> Size[T.Any]:  #94 (line in Coconut source)
    """
    unitless :: Number -> Size a
    """  #97 (line in Coconut source)
    return SimpleSize(cssNumberText(n))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unitless)  #94 (line in Coconut source)


def _unit(name: str, n: Number) -> Size[T.Any]:  #101 (line in Coconut source)
    return SimpleSize(cssNumberText(n) + name)  #101 (line in Coconut source)


#: cm, mm, inches, px, pt, pc, em, ex, ch, rem, lh, rlh, vw,
#:     vh, vmin, vmax, vb, vi, svw, svh, lvw, lvh, dvw, dvh, fr :: Number -> Size LengthUnit
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit)  #101 (line in Coconut source)


cm: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "cm")  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)
mm: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "mm")  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)
inches: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "in")  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)
px: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "px")  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)
pt: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "pt")  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)
pc: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "pc")  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)
em: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "em")  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)
ex: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "ex")  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)
ch: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "ch")  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)
rem: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "rem")  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)
lh: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "lh")  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)
rlh: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "rlh")  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)
vw: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "vw")  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)
vh: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "vh")  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)
vmin: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "vmin")  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)
vmax: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "vmax")  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)
vb: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "vb")  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)
vi: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "vi")  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)
svw: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "svw")  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)
svh: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "svh")  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)
lvw: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "lvw")  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)
lvh: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "lvh")  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)
dvw: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "dvw")  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)
dvh: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "dvh")  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)
fr: _coconut.typing.Callable[[Number], Size[LengthUnit]] = _coconut_partial(_unit, "fr")  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)

#: pct :: Number -> Size Percentage
pct: _coconut.typing.Callable[[Number], Size[Percentage]] = _coconut_partial(_unit, "%")  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)

#: maxContent, minContent, available, fitContent :: Size LengthUnit
maxContent: Size[LengthUnit] = SimpleSize("max-content")  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)
minContent: Size[LengthUnit] = SimpleSize("min-content")  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)
available: Size[LengthUnit] = SimpleSize("available")  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)
fitContent: Size[LengthUnit] = SimpleSize("fit-content")  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def sym(prop: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_A_1, _coconut_typevar_A_1, _coconut_typevar_A_1], T.Any], x: _coconut_typevar_A_1) -> T.Any:  #142 (line in Coconut source)
    """
    sym :: (a -> a -> a -> a -> Css) -> a -> Css
    -- the same on every side: sym(padding, px(5))
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(prop)(x, x, x, x)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sym)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def sym2(prop: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any], tb: T.Any, lr: T.Any) -> T.Any:  #150 (line in Coconut source)
    """
    sym2 :: (tb -> lr -> tb -> lr -> Css) -> tb -> lr -> Css
    -- one size at the top and bottom, and another at the left and right
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(prop)(tb, lr, tb, lr)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sym2)  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def sym3(  #158 (line in Coconut source)
    prop: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any],  #159 (line in Coconut source)
    tb: T.Any,  #160 (line in Coconut source)
    l: T.Any,  #161 (line in Coconut source)
    r: T.Any  #162 (line in Coconut source)
    ) -> T.Any:  #163 (line in Coconut source)
    """
    sym3 :: (tb -> l -> tb -> r -> Css) -> tb -> l -> r -> Css
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(prop)(tb, l, tb, r)  #167 (line in Coconut source)


# Angles:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sym3)  #158 (line in Coconut source)


class Angle(Value):  #173 (line in Coconut source)
    """
    newtype Angle a = Angle Value
    -- where one is needed, a number can be given instead, which is one of degrees
    """  #177 (line in Coconut source)


def deg(n: Number) -> Angle:  #180 (line in Coconut source)
    """
    deg :: Number -> Angle Deg
    """  #183 (line in Coconut source)
    return Angle(cssNumberText(n) + "deg")  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deg)  #180 (line in Coconut source)


def rad(n: Number) -> Angle:  #187 (line in Coconut source)
    """
    rad :: Number -> Angle Rad
    """  #190 (line in Coconut source)
    return Angle(cssNumberText(n) + "rad")  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rad)  #187 (line in Coconut source)


def grad(n: Number) -> Angle:  #194 (line in Coconut source)
    """
    grad :: Number -> Angle Grad
    """  #197 (line in Coconut source)
    return Angle(cssNumberText(n) + "grad")  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grad)  #194 (line in Coconut source)


def turn(n: Number) -> Angle:  #201 (line in Coconut source)
    """
    turn :: Number -> Angle Turn
    """  #204 (line in Coconut source)
    return Angle(cssNumberText(n) + "turn")  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(turn)  #201 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _angle(x: T.Any) -> T.Any:  #208 (line in Coconut source)
    if (isinstance)(x, (Value, str)):  #208 (line in Coconut source)
        return x  #208 (line in Coconut source)
    return _coconut_tail_call_of(deg)(x)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_angle)  #208 (line in Coconut source)


__all__ = [  #211 (line in Coconut source)
    "Length",  #212 (line in Coconut source)
    "Percent",  #213 (line in Coconut source)
    "cm",  #214 (line in Coconut source)
    "mm",  #215 (line in Coconut source)
    "inches",  #216 (line in Coconut source)
    "px",  #217 (line in Coconut source)
    "pt",  #218 (line in Coconut source)
    "pc",  #219 (line in Coconut source)
    "em",  #220 (line in Coconut source)
    "ex",  #221 (line in Coconut source)
    "ch",  #222 (line in Coconut source)
    "rem",  #223 (line in Coconut source)
    "lh",  #224 (line in Coconut source)
    "rlh",  #225 (line in Coconut source)
    "vw",  #226 (line in Coconut source)
    "vh",  #227 (line in Coconut source)
    "vmin",  #228 (line in Coconut source)
    "vmax",  #229 (line in Coconut source)
    "vb",  #230 (line in Coconut source)
    "vi",  #231 (line in Coconut source)
    "svw",  #232 (line in Coconut source)
    "svh",  #233 (line in Coconut source)
    "lvw",  #234 (line in Coconut source)
    "lvh",  #235 (line in Coconut source)
    "dvw",  #236 (line in Coconut source)
    "dvh",  #237 (line in Coconut source)
    "fr",  #238 (line in Coconut source)
    "pct",  #239 (line in Coconut source)
    "LengthUnit",  #240 (line in Coconut source)
    "Percentage",  #241 (line in Coconut source)
    "Combination",  #242 (line in Coconut source)
    "Size",  #243 (line in Coconut source)
    "SimpleSize",  #244 (line in Coconut source)
    "SumSize",  #245 (line in Coconut source)
    "DiffSize",  #246 (line in Coconut source)
    "MultSize",  #247 (line in Coconut source)
    "DivSize",  #248 (line in Coconut source)
    "sizeToText",  #249 (line in Coconut source)
    "nil",  #250 (line in Coconut source)
    "unitless",  #251 (line in Coconut source)
    "maxContent",  #252 (line in Coconut source)
    "minContent",  #253 (line in Coconut source)
    "available",  #254 (line in Coconut source)
    "fitContent",  #255 (line in Coconut source)
    "sym",  #256 (line in Coconut source)
    "sym2",  #257 (line in Coconut source)
    "sym3",  #258 (line in Coconut source)
    "Angle",  #259 (line in Coconut source)
    "deg",  #260 (line in Coconut source)
    "rad",  #261 (line in Coconut source)
    "grad",  #262 (line in Coconut source)
    "turn"]  #263 (line in Coconut source)
