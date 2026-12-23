#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf9ba27f2

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/System/Cron/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Cron.Types (from the cron package): when to run something.

    # every quarter of an hour, on weekdays
    everyMinute._replace(
        minute=Minutes(StepField(Star(), 15)),
        dayOfWeek=DaysOfWeek(Field(RangeField(1, 5))),
    )

The functions whose names start with mk check that the numbers they're given
make sense; the constructors don't. It's usually easier to write a schedule as
text, for System.Cron.Parser's parseCronSchedule.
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)

from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #18 (line in Coconut source)
from prelude.Data.List.NonEmpty import toList  #18 (line in Coconut source)


# Fields:


class _coconut_union_BaseField(_coconut.union_base):  #24 (line in Coconut source)
    """
    data BaseField = Star | SpecificField' SpecificField | RangeField' RangeField
    -- Star() matches anything, SpecificField(1) only 1, and RangeField(1, 3)
    --  from 1 to 3. (Haskell's are wrapped twice, since each of these is a
    --  type there too)
    """  #30 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Star], _coconut.typing.Type[SpecificField], _coconut.typing.Type[RangeField]], ...]]'  #24 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BaseField]]'  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_union_variants = ('Star', 'SpecificField', 'RangeField')  #24 (line in Coconut source)

    @_coconut_tco  #36 (line in Coconut source)
    def __show__(self: BaseField) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #36 (line in Coconut source)
        return _coconut_tail_call_of(_written)(self)  #36 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #24 (line in Coconut source)
_coconut.class_named(_coconut_py_str('BaseField'))(_coconut_union_BaseField)  #24 (line in Coconut source)
class Star(_coconut_union_BaseField, _coconut.collections.namedtuple("Star", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class SpecificField(_coconut_union_BaseField, _coconut.typing.NamedTuple("SpecificField", [("specificField", 'int')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('specificField',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        specificField: int  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (specificField,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('specificField',))  #32 (line in Coconut source)
class RangeField(_coconut_union_BaseField, _coconut.typing.NamedTuple("RangeField", [("rfBegin", 'int'), ("rfEnd", 'int')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('rfBegin', 'rfEnd')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        rfBegin: int  #33 (line in Coconut source)
        rfEnd: int  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rfBegin, rfEnd,) = _coconut.data_field_getters(2)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rfBegin', 'rfEnd'))  #33 (line in Coconut source)

if TYPE_CHECKING:  #24 (line in Coconut source)
    BaseField = Star | SpecificField | RangeField  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_union_BaseField.__union_variants__ = (Star, SpecificField, RangeField)  #24 (line in Coconut source)
    _coconut_union_BaseField.__union__ = _coconut_union_BaseField  #24 (line in Coconut source)
    BaseField = _coconut_union_BaseField  #24 (line in Coconut source)

class _coconut_union_CronField(_coconut.union_base):  #39 (line in Coconut source)
    """
    data CronField = Field BaseField | ListField (NonEmpty BaseField) | StepField' StepField
    -- ListField(fs) matches what any of fs do, and StepField(f, n) every nth
    --  of what f does. A list of one field is the same as that field
    """  #44 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Field], _coconut.typing.Type[ListField], _coconut.typing.Type[StepField]], ...]]'  #39 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CronField]]'  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        _coconut_union_variants = ('Field', 'ListField', 'StepField')  #39 (line in Coconut source)

    @_coconut_tco  #50 (line in Coconut source)
    def __show__(self: CronField) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
        return _coconut_tail_call_of(_written)(self)  #50 (line in Coconut source)


    def __eq__(self: CronField, other: object) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
        return (isinstance)(other, CronField) and _parts(self) == _parts(other)  #53 (line in Coconut source)


    def __ne__(self: CronField, other: object) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
        return not self == other  #55 (line in Coconut source)


    def __hash__(self: CronField) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
        return hash(_parts(self))  #57 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #39 (line in Coconut source)
_coconut.class_named(_coconut_py_str('CronField'))(_coconut_union_CronField)  #39 (line in Coconut source)
class Field(_coconut_union_CronField, _coconut.typing.NamedTuple("Field", [("field", 'BaseField')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('field',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        field: BaseField  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field',))  #45 (line in Coconut source)
class ListField(_coconut_union_CronField, _coconut.typing.NamedTuple("ListField", [("fields", 'NonEmpty[BaseField]')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('fields',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        fields: NonEmpty[BaseField]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fields,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fields',))  #46 (line in Coconut source)
class StepField(_coconut_union_CronField, _coconut.typing.NamedTuple("StepField", [("sfField", 'BaseField'), ("sfStepping", 'int')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('sfField', 'sfStepping')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        sfField: BaseField  #47 (line in Coconut source)
        sfStepping: int  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sfField, sfStepping,) = _coconut.data_field_getters(2)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sfField', 'sfStepping'))  #47 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    CronField = Field | ListField | StepField  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _coconut_union_CronField.__union_variants__ = (Field, ListField, StepField)  #39 (line in Coconut source)
    _coconut_union_CronField.__union__ = _coconut_union_CronField  #39 (line in Coconut source)
    CronField = _coconut_union_CronField  #39 (line in Coconut source)

if TYPE_CHECKING:  #60 (line in Coconut source)
    def _parts(field: CronField) -> _coconut.typing.Union[(_coconut.typing.Tuple[T.List[BaseField], int]), T.Tuple[T.Any, ...]]:  #60 (line in Coconut source)
        """What makes a field equal to another."""  #60 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #60 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(field: CronField) -> None:  #60 (line in Coconut source)
        if _coconut.isinstance(field, Field) or _coconut.isinstance(field, ListField) or _coconut.isinstance(field, StepField):  #60 (line in Coconut source)
            pass  #60 (line in Coconut source)
        else:  #60 (line in Coconut source)
            _coconut.match_must_be_total(field)  #60 (line in Coconut source)

else:  #60 (line in Coconut source)
    @_coconut_match_params('1 field', {"field": 'CronField', "return": '_coconut.typing.Union[(_coconut.typing.Tuple[T.List[BaseField], int]), T.Tuple[T.Any, ...]]'})  #60 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
        """What makes a field equal to another."""  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #60 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #63 (line in Coconut source)
                f = _coconut_sentinel  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Field):  #63 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Field and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Field, 'Field', 1)  #63 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_1[0]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                f = _coconut_match_set_name_f  #63 (line in Coconut source)

                return (1, f)  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
                _coconut_match_set_name_fs = _coconut_sentinel  #64 (line in Coconut source)
                fs = _coconut_sentinel  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ListField):  #64 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is ListField and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, ListField, 'ListField', 1)  #64 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_fs = _coconut_match_temp_3[0]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                fs = _coconut_match_set_name_fs  #64 (line in Coconut source)

                return (1, *toList(fs))  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #65 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #65 (line in Coconut source)
                f = _coconut_sentinel  #65 (line in Coconut source)
                step = _coconut_sentinel  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, StepField):  #65 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is StepField and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, StepField, 'StepField', 2)  #65 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #65 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_5[0]  #65 (line in Coconut source)
                        _coconut_match_set_name_step = _coconut_match_temp_5[1]  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                f = _coconut_match_set_name_f  #65 (line in Coconut source)
                step = _coconut_match_set_name_step  #65 (line in Coconut source)

                return (step, "/", f)  #65 (line in Coconut source)



        if _coconut_match_check_0 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts:', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




@_coconut_tco  #68 (line in Coconut source)
def mkSpecificField(n: int) -> Maybe[BaseField]:  #68 (line in Coconut source)
    """
    mkSpecificField :: Int -> Maybe SpecificField
    -- nothing for a negative number
    """  #72 (line in Coconut source)
    if n >= 0:  #73 (line in Coconut source)
        return _coconut_tail_call_of(Just)(SpecificField(n))  #73 (line in Coconut source)
    return nothing  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSpecificField)  #68 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def mkRangeField(begin: int, end: int) -> Maybe[BaseField]:  #76 (line in Coconut source)
    """
    mkRangeField :: Int -> Int -> Maybe RangeField
    -- nothing if it ends before it begins
    """  #80 (line in Coconut source)
    if begin <= end:  #81 (line in Coconut source)
        return _coconut_tail_call_of(Just)(RangeField(begin, end))  #81 (line in Coconut source)
    return nothing  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkRangeField)  #76 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def mkStepField(field: BaseField, step: int) -> Maybe[CronField]:  #84 (line in Coconut source)
    """
    mkStepField :: BaseField -> Int -> Maybe StepField
    -- nothing for a step that isn't positive
    """  #88 (line in Coconut source)
    if step > 0:  #89 (line in Coconut source)
        return _coconut_tail_call_of(Just)(StepField(field, step))  #89 (line in Coconut source)
    return nothing  #89 (line in Coconut source)


# The parts of a schedule:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStepField)  #84 (line in Coconut source)


class Minutes(_coconut.typing.NamedTuple("Minutes", [("minuteSpec", 'CronField')])):  #95 (line in Coconut source)
    """newtype MinuteSpec = Minutes {minuteSpec :: CronField}"""  #96 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('minuteSpec',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        minuteSpec: CronField  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minuteSpec,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)

    @_coconut_tco  #97 (line in Coconut source)
    def __show__(self) -> str:  #97 (line in Coconut source)
        return _coconut_tail_call_of(_written)(self)  #97 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minuteSpec',))  #97 (line in Coconut source)

class Hours(_coconut.typing.NamedTuple("Hours", [("hourSpec", 'CronField')])):  #100 (line in Coconut source)
    """newtype HourSpec = Hours {hourSpec :: CronField}"""  #101 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('hourSpec',)  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        hourSpec: CronField  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hourSpec,) = _coconut.data_field_getters(1)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)

    @_coconut_tco  #102 (line in Coconut source)
    def __show__(self) -> str:  #102 (line in Coconut source)
        return _coconut_tail_call_of(_written)(self)  #102 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hourSpec',))  #102 (line in Coconut source)

class DaysOfMonth(_coconut.typing.NamedTuple("DaysOfMonth", [("dayOfMonthSpec", 'CronField')])):  #105 (line in Coconut source)
    """newtype DayOfMonthSpec = DaysOfMonth {dayOfMonthSpec :: CronField}"""  #106 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('dayOfMonthSpec',)  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        dayOfMonthSpec: CronField  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dayOfMonthSpec,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)

    @_coconut_tco  #107 (line in Coconut source)
    def __show__(self) -> str:  #107 (line in Coconut source)
        return _coconut_tail_call_of(_written)(self)  #107 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dayOfMonthSpec',))  #107 (line in Coconut source)

class Months(_coconut.typing.NamedTuple("Months", [("monthSpec", 'CronField')])):  #110 (line in Coconut source)
    """newtype MonthSpec = Months {monthSpec :: CronField}"""  #111 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('monthSpec',)  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        monthSpec: CronField  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (monthSpec,) = _coconut.data_field_getters(1)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)

    @_coconut_tco  #112 (line in Coconut source)
    def __show__(self) -> str:  #112 (line in Coconut source)
        return _coconut_tail_call_of(_written)(self)  #112 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('monthSpec',))  #112 (line in Coconut source)

class DaysOfWeek(_coconut.typing.NamedTuple("DaysOfWeek", [("dayOfWeekSpec", 'CronField')])):  #115 (line in Coconut source)
    """
    newtype DayOfWeekSpec = DaysOfWeek {dayOfWeekSpec :: CronField}
    -- Sunday is both 0 and 7
    """  #119 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('dayOfWeekSpec',)  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        dayOfWeekSpec: CronField  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dayOfWeekSpec,) = _coconut.data_field_getters(1)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)

    @_coconut_tco  #120 (line in Coconut source)
    def __show__(self) -> str:  #120 (line in Coconut source)
        return _coconut_tail_call_of(_written)(self)  #120 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dayOfWeekSpec',))  #120 (line in Coconut source)

if TYPE_CHECKING:  #123 (line in Coconut source)
    MinuteSpec = _coconut.TypeAliasType("MinuteSpec", 'Minutes')  # type: _coconut.typing.TypeAlias  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    MinuteSpec = _coconut_type_alias('MinuteSpec', 'Minutes', _coconut.globals())  #123 (line in Coconut source)

if TYPE_CHECKING:  #124 (line in Coconut source)
    HourSpec = _coconut.TypeAliasType("HourSpec", 'Hours')  # type: _coconut.typing.TypeAlias  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    HourSpec = _coconut_type_alias('HourSpec', 'Hours', _coconut.globals())  #124 (line in Coconut source)

if TYPE_CHECKING:  #125 (line in Coconut source)
    DayOfMonthSpec = _coconut.TypeAliasType("DayOfMonthSpec", 'DaysOfMonth')  # type: _coconut.typing.TypeAlias  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    DayOfMonthSpec = _coconut_type_alias('DayOfMonthSpec', 'DaysOfMonth', _coconut.globals())  #125 (line in Coconut source)

if TYPE_CHECKING:  #126 (line in Coconut source)
    MonthSpec = _coconut.TypeAliasType("MonthSpec", 'Months')  # type: _coconut.typing.TypeAlias  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    MonthSpec = _coconut_type_alias('MonthSpec', 'Months', _coconut.globals())  #126 (line in Coconut source)

if TYPE_CHECKING:  #127 (line in Coconut source)
    DayOfWeekSpec = _coconut.TypeAliasType("DayOfWeekSpec", 'DaysOfWeek')  # type: _coconut.typing.TypeAlias  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    DayOfWeekSpec = _coconut_type_alias('DayOfWeekSpec', 'DaysOfWeek', _coconut.globals())  #127 (line in Coconut source)



if TYPE_CHECKING:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def _within(least: int, most: int, field: _coconut.typing.Union[BaseField, CronField]) -> bool:  #130 (line in Coconut source)
        """Whether all of a field's numbers are between least and most."""  #130 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #130 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(least: int, most: int, field: _coconut.typing.Union[BaseField, CronField]) -> None:  #130 (line in Coconut source)
        if _coconut.isinstance(field, Star) or _coconut.isinstance(field, SpecificField) or _coconut.isinstance(field, RangeField) or _coconut.isinstance(field, Field) or _coconut.isinstance(field, ListField) or _coconut.isinstance(field, StepField):  #130 (line in Coconut source)
            pass  #130 (line in Coconut source)
        else:  #130 (line in Coconut source)
            _coconut.match_must_be_total(field)  #130 (line in Coconut source)

else:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    @_coconut_match_params('3 least, most, field', {"least": 'int', "most": 'int', "field": '_coconut.typing.Union[BaseField, CronField]', "return": 'bool'})  #131 (line in Coconut source)
    def _within(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)
        """Whether all of a field's numbers are between least and most."""  #130 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #130 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #130 (line in Coconut source)
        while True:  #130 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #130 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #130 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
            if not _coconut_match_check_1:  #133 (line in Coconut source)
                if _coconut_match_args_len == 3:  #133 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #133 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Star):  #133 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Star and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, Star, 'Star', 0)  #133 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #133 (line in Coconut source)
                            if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                _coconut_match_check_1 = True  #133 (line in Coconut source)
                if _coconut_match_check_1:  #133 (line in Coconut source)

                    return True  #133 (line in Coconut source)

            if not _coconut_match_check_1:  #134 (line in Coconut source)
                if TYPE_CHECKING:  #134 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #134 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_sentinel  #134 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_sentinel  #134 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #134 (line in Coconut source)
                    least = _coconut_sentinel  #134 (line in Coconut source)
                    most = _coconut_sentinel  #134 (line in Coconut source)
                    n = _coconut_sentinel  #134 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("least" not in _coconut_match_kwargs) and ("most" not in _coconut_match_kwargs):  #134 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_args[0]  #134 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_args[1]  #134 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #134 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, SpecificField):  #134 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is SpecificField and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, SpecificField, 'SpecificField', 1)  #134 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #134 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_9[0]  #134 (line in Coconut source)
                            if not _coconut_match_kwargs:  #134 (line in Coconut source)
                                _coconut_match_check_1 = True  #134 (line in Coconut source)
                if _coconut_match_check_1:  #134 (line in Coconut source)
                    least = _coconut_match_set_name_least  #134 (line in Coconut source)
                    most = _coconut_match_set_name_most  #134 (line in Coconut source)
                    n = _coconut_match_set_name_n  #134 (line in Coconut source)

                    return least <= n <= most  #134 (line in Coconut source)

            if not _coconut_match_check_1:  #135 (line in Coconut source)
                if TYPE_CHECKING:  #135 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #135 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_sentinel  #135 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_sentinel  #135 (line in Coconut source)
                    _coconut_match_set_name_begin = _coconut_sentinel  #135 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_sentinel  #135 (line in Coconut source)
                    least = _coconut_sentinel  #135 (line in Coconut source)
                    most = _coconut_sentinel  #135 (line in Coconut source)
                    begin = _coconut_sentinel  #135 (line in Coconut source)
                    end = _coconut_sentinel  #135 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("least" not in _coconut_match_kwargs) and ("most" not in _coconut_match_kwargs):  #135 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_args[0]  #135 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_args[1]  #135 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2]  #135 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, RangeField):  #135 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is RangeField and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, RangeField, 'RangeField', 2)  #135 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #135 (line in Coconut source)
                            _coconut_match_set_name_begin = _coconut_match_temp_11[0]  #135 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_11[1]  #135 (line in Coconut source)
                            if not _coconut_match_kwargs:  #135 (line in Coconut source)
                                _coconut_match_check_1 = True  #135 (line in Coconut source)
                if _coconut_match_check_1:  #135 (line in Coconut source)
                    least = _coconut_match_set_name_least  #135 (line in Coconut source)
                    most = _coconut_match_set_name_most  #135 (line in Coconut source)
                    begin = _coconut_match_set_name_begin  #135 (line in Coconut source)
                    end = _coconut_match_set_name_end  #135 (line in Coconut source)

                    return least <= begin <= most and least <= end <= most  #135 (line in Coconut source)

            if not _coconut_match_check_1:  #136 (line in Coconut source)
                if TYPE_CHECKING:  #136 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #136 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_sentinel  #136 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_sentinel  #136 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #136 (line in Coconut source)
                    least = _coconut_sentinel  #136 (line in Coconut source)
                    most = _coconut_sentinel  #136 (line in Coconut source)
                    f = _coconut_sentinel  #136 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("least" not in _coconut_match_kwargs) and ("most" not in _coconut_match_kwargs):  #136 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_args[0]  #136 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_args[1]  #136 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2]  #136 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Field):  #136 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Field and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Field, 'Field', 1)  #136 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #136 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_13[0]  #136 (line in Coconut source)
                            if not _coconut_match_kwargs:  #136 (line in Coconut source)
                                _coconut_match_check_1 = True  #136 (line in Coconut source)
                if _coconut_match_check_1:  #136 (line in Coconut source)
                    least = _coconut_match_set_name_least  #136 (line in Coconut source)
                    most = _coconut_match_set_name_most  #136 (line in Coconut source)
                    f = _coconut_match_set_name_f  #136 (line in Coconut source)

                    try:  #136 (line in Coconut source)
                        _coconut_tre_check_0 = _within is _coconut_recursive_func_0  #136 (line in Coconut source)
                    except _coconut.NameError:  #136 (line in Coconut source)
                        _coconut_tre_check_0 = False  #136 (line in Coconut source)
                    if _coconut_tre_check_0:  #136 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(least, most, f)  #136 (line in Coconut source)
                        continue  #136 (line in Coconut source)
                    else:  #136 (line in Coconut source)
                        return _coconut_tail_call_of(_within)(least, most, f)  #136 (line in Coconut source)


            if not _coconut_match_check_1:  #137 (line in Coconut source)
                if TYPE_CHECKING:  #137 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #137 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_sentinel  #137 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_sentinel  #137 (line in Coconut source)
                    _coconut_match_set_name_fs = _coconut_sentinel  #137 (line in Coconut source)
                    least = _coconut_sentinel  #137 (line in Coconut source)
                    most = _coconut_sentinel  #137 (line in Coconut source)
                    fs = _coconut_sentinel  #137 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("least" not in _coconut_match_kwargs) and ("most" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_args[0]  #137 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_args[1]  #137 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2]  #137 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, ListField):  #137 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is ListField and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, ListField, 'ListField', 1)  #137 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #137 (line in Coconut source)
                            _coconut_match_set_name_fs = _coconut_match_temp_15[0]  #137 (line in Coconut source)
                            if not _coconut_match_kwargs:  #137 (line in Coconut source)
                                _coconut_match_check_1 = True  #137 (line in Coconut source)
                if _coconut_match_check_1:  #137 (line in Coconut source)
                    least = _coconut_match_set_name_least  #137 (line in Coconut source)
                    most = _coconut_match_set_name_most  #137 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #137 (line in Coconut source)

                    return all(map(_coconut_partial(_within, least, most), toList(fs)))  #137 (line in Coconut source)

            if not _coconut_match_check_1:  #138 (line in Coconut source)
                if TYPE_CHECKING:  #138 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #138 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_sentinel  #138 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_sentinel  #138 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #138 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_sentinel  #138 (line in Coconut source)
                    least = _coconut_sentinel  #138 (line in Coconut source)
                    most = _coconut_sentinel  #138 (line in Coconut source)
                    f = _coconut_sentinel  #138 (line in Coconut source)
                    step = _coconut_sentinel  #138 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("least" not in _coconut_match_kwargs) and ("most" not in _coconut_match_kwargs):  #138 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_args[0]  #138 (line in Coconut source)
                    _coconut_match_set_name_most = _coconut_match_args[1]  #138 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2]  #138 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, StepField):  #138 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is StepField and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, StepField, 'StepField', 2)  #138 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #138 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_17[0]  #138 (line in Coconut source)
                            _coconut_match_set_name_step = _coconut_match_temp_17[1]  #138 (line in Coconut source)
                            if not _coconut_match_kwargs:  #138 (line in Coconut source)
                                _coconut_match_check_1 = True  #138 (line in Coconut source)
                if _coconut_match_check_1:  #138 (line in Coconut source)
                    least = _coconut_match_set_name_least  #138 (line in Coconut source)
                    most = _coconut_match_set_name_most  #138 (line in Coconut source)
                    f = _coconut_match_set_name_f  #138 (line in Coconut source)
                    step = _coconut_match_set_name_step  #138 (line in Coconut source)

                    return _within(least, most, f) and least <= step <= most  #138 (line in Coconut source)



            if _coconut_match_check_1 is False:  #130 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _within:', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)
            return None  #130 (line in Coconut source)

    _coconut_recursive_func_0 = _within  #130 (line in Coconut source)



_coconut_typevar_Spec_0 = _coconut.typing.TypeVar("_coconut_typevar_Spec_0", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def _checked(make: _coconut.typing.Callable[[CronField], _coconut_typevar_Spec_0], least: int, most: int, field: CronField) -> Maybe[_coconut_typevar_Spec_0]:  #141 (line in Coconut source)
    if _within(least, most, field):  #142 (line in Coconut source)
        return _coconut_tail_call_of(Just)(make(field))  #142 (line in Coconut source)
    return nothing  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #141 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def mkMinuteSpec(field: CronField) -> Maybe[Minutes]:  #145 (line in Coconut source)
    """
    mkMinuteSpec :: CronField -> Maybe MinuteSpec
    -- nothing if a number isn't between 0 and 59
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(Minutes, 0, 59, field)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkMinuteSpec)  #145 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def mkHourSpec(field: CronField) -> Maybe[Hours]:  #153 (line in Coconut source)
    """
    mkHourSpec :: CronField -> Maybe HourSpec
    -- nothing if a number isn't between 0 and 23
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(Hours, 0, 23, field)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkHourSpec)  #153 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def mkDayOfMonthSpec(field: CronField) -> Maybe[DaysOfMonth]:  #161 (line in Coconut source)
    """
    mkDayOfMonthSpec :: CronField -> Maybe DayOfMonthSpec
    -- nothing if a number isn't between 1 and 31
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(DaysOfMonth, 1, 31, field)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkDayOfMonthSpec)  #161 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def mkMonthSpec(field: CronField) -> Maybe[Months]:  #169 (line in Coconut source)
    """
    mkMonthSpec :: CronField -> Maybe MonthSpec
    -- nothing if a number isn't between 1 and 12
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(Months, 1, 12, field)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkMonthSpec)  #169 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def mkDayOfWeekSpec(field: CronField) -> Maybe[DaysOfWeek]:  #177 (line in Coconut source)
    """
    mkDayOfWeekSpec :: CronField -> Maybe DayOfWeekSpec
    -- nothing if a number isn't between 0 and 7
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(_checked)(DaysOfWeek, 0, 7, field)  #182 (line in Coconut source)


# Schedules:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkDayOfWeekSpec)  #177 (line in Coconut source)


class CronSchedule(_coconut.typing.NamedTuple("CronSchedule", [("minute", 'Minutes'), ("hour", 'Hours'), ("dayOfMonth", 'DaysOfMonth'), ("month", 'Months'), ("dayOfWeek", 'DaysOfWeek')])):  #188 (line in Coconut source)
    """
    data CronSchedule = CronSchedule {minute :: MinuteSpec, hour :: HourSpec, dayOfMonth :: DayOfMonthSpec, month :: MonthSpec, dayOfWeek :: DayOfWeekSpec}
    -- which minutes to run something in. If both its day of the month and of
    --  the week are given, then only one has to match
    """  #199 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('minute', 'hour', 'dayOfMonth', 'month', 'dayOfWeek')  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        minute: Minutes  #188 (line in Coconut source)
        hour: Hours  #188 (line in Coconut source)
        dayOfMonth: DaysOfMonth  #188 (line in Coconut source)
        month: Months  #188 (line in Coconut source)
        dayOfWeek: DaysOfWeek  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (minute, hour, dayOfMonth, month, dayOfWeek,) = _coconut.data_field_getters(5)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)

    def __show__(self) -> str:  #200 (line in Coconut source)
        return "CronSchedule " + _written(self)  #200 (line in Coconut source)


#: everyMinute :: CronSchedule
#: -- * * * * *

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('minute', 'hour', 'dayOfMonth', 'month', 'dayOfWeek'))  #200 (line in Coconut source)

everyMinute = CronSchedule(  #205 (line in Coconut source)
    Minutes(Field(Star())), Hours(Field(Star())), DaysOfMonth(Field(Star())), Months(Field(Star())),  #206 (line in Coconut source)
    DaysOfWeek(Field(Star())))  #207 (line in Coconut source)

#: hourly :: CronSchedule
#: -- 0 * * * *
hourly = everyMinute._replace(minute=Minutes(Field(SpecificField(0))))  #212 (line in Coconut source)

#: daily :: CronSchedule
#: -- 0 0 * * *
daily = hourly._replace(hour=Hours(Field(SpecificField(0))))  #216 (line in Coconut source)

#: weekly :: CronSchedule
#: -- 0 0 * * 0
weekly = daily._replace(dayOfWeek=DaysOfWeek(Field(SpecificField(0))))  #220 (line in Coconut source)

#: monthly :: CronSchedule
#: -- 0 0 1 * *
monthly = daily._replace(dayOfMonth=DaysOfMonth(Field(SpecificField(1))))  #224 (line in Coconut source)

#: yearly :: CronSchedule
#: -- 0 0 1 1 *
yearly = monthly._replace(month=Months(Field(SpecificField(1))))  #228 (line in Coconut source)


# Crontabs:


class CronCommand(_coconut.typing.NamedTuple("CronCommand", [("cronCommand", 'str')])):  #234 (line in Coconut source)
    """newtype CronCommand = CronCommand {cronCommand :: Text}"""  #235 (line in Coconut source)
    __slots__ = ()  #234 (line in Coconut source)
    _coconut_is_data = True  #234 (line in Coconut source)
    __match_args__ = ('cronCommand',)  #234 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #234 (line in Coconut source)
    def __eq__(self, other):  #234 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #234 (line in Coconut source)
    def __hash__(self):  #234 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #234 (line in Coconut source)
    if not TYPE_CHECKING:  #234 (line in Coconut source)
        cronCommand: str  #234 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #234 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #234 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #234 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #234 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #234 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cronCommand,) = _coconut.data_field_getters(1)  #234 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #234 (line in Coconut source)
    __record_syntax__ = True  #236 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cronCommand',))  #236 (line in Coconut source)

class _coconut_union_CrontabEntry(_coconut.union_base):  #239 (line in Coconut source)
    """data CrontabEntry = CommandEntry CronSchedule CronCommand | EnvVariable Text Text"""  #240 (line in Coconut source)
    __slots__ = ()  #239 (line in Coconut source)
    if TYPE_CHECKING:  #239 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CommandEntry], _coconut.typing.Type[EnvVariable]], ...]]'  #239 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CrontabEntry]]'  #239 (line in Coconut source)
    else:  #239 (line in Coconut source)
        _coconut_union_variants = ('CommandEntry', 'EnvVariable')  #239 (line in Coconut source)

    @_coconut_tco  #245 (line in Coconut source)
    def __show__(self: CrontabEntry) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #245 (line in Coconut source)
        return _coconut_tail_call_of(_written)(self)  #245 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #239 (line in Coconut source)
_coconut.class_named(_coconut_py_str('CrontabEntry'))(_coconut_union_CrontabEntry)  #239 (line in Coconut source)
class CommandEntry(_coconut_union_CrontabEntry, _coconut.typing.NamedTuple("CommandEntry", [("schedule", 'CronSchedule'), ("command", 'CronCommand')]), _coconut.union_variant):  #241 (line in Coconut source)
    __slots__ = ()  #241 (line in Coconut source)
    _coconut_is_data = True  #241 (line in Coconut source)
    __match_args__ = ('schedule', 'command')  #241 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #241 (line in Coconut source)
    def __eq__(self, other):  #241 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #241 (line in Coconut source)
    def __hash__(self):  #241 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #241 (line in Coconut source)
    if not TYPE_CHECKING:  #241 (line in Coconut source)
        schedule: CronSchedule  #241 (line in Coconut source)
        command: CronCommand  #241 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #241 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #241 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #241 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #241 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #241 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (schedule, command,) = _coconut.data_field_getters(2)  #241 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #241 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('schedule', 'command'))  #241 (line in Coconut source)
class EnvVariable(_coconut_union_CrontabEntry, _coconut.typing.NamedTuple("EnvVariable", [("name", 'str'), ("value", 'str')]), _coconut.union_variant):  #242 (line in Coconut source)
    __slots__ = ()  #242 (line in Coconut source)
    _coconut_is_data = True  #242 (line in Coconut source)
    __match_args__ = ('name', 'value')  #242 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #242 (line in Coconut source)
    def __eq__(self, other):  #242 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #242 (line in Coconut source)
    def __hash__(self):  #242 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #242 (line in Coconut source)
    if not TYPE_CHECKING:  #242 (line in Coconut source)
        name: str  #242 (line in Coconut source)
        value: str  #242 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #242 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #242 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #242 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #242 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #242 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #242 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #242 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #242 (line in Coconut source)

if TYPE_CHECKING:  #239 (line in Coconut source)
    CrontabEntry = CommandEntry | EnvVariable  #239 (line in Coconut source)
else:  #239 (line in Coconut source)
    _coconut_union_CrontabEntry.__union_variants__ = (CommandEntry, EnvVariable)  #239 (line in Coconut source)
    _coconut_union_CrontabEntry.__union__ = _coconut_union_CrontabEntry  #239 (line in Coconut source)
    CrontabEntry = _coconut_union_CrontabEntry  #239 (line in Coconut source)

class Crontab(_coconut.typing.NamedTuple("Crontab", [("crontabEntries", 'T.List[CrontabEntry]')])):  #248 (line in Coconut source)
    """newtype Crontab = Crontab {crontabEntries :: [CrontabEntry]}"""  #249 (line in Coconut source)
    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('crontabEntries',)  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        crontabEntries: T.List[CrontabEntry]  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (crontabEntries,) = _coconut.data_field_getters(1)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)

    @_coconut_tco  #250 (line in Coconut source)
    def __show__(self) -> str:  #250 (line in Coconut source)
        return _coconut_tail_call_of(_written)(self)  #250 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('crontabEntries',))  #250 (line in Coconut source)

if TYPE_CHECKING:  #253 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    def _written(x: T.Any) -> str:  #253 (line in Coconut source)
        """How a part of a crontab is written."""  #253 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #253 (line in Coconut source)
else:  #253 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'T.Any', "return": 'str'})  #254 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #253 (line in Coconut source)
        """How a part of a crontab is written."""  #253 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #253 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #253 (line in Coconut source)
        while True:  #253 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #253 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #253 (line in Coconut source)

            if TYPE_CHECKING:  #253 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #253 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #253 (line in Coconut source)
            if not _coconut_match_check_2:  #256 (line in Coconut source)
                if _coconut_match_args_len == 1:  #256 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #256 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Star):  #256 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Star and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, Star, 'Star', 0)  #256 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #256 (line in Coconut source)
                            if not _coconut_match_kwargs:  #256 (line in Coconut source)
                                _coconut_match_check_2 = True  #256 (line in Coconut source)
                if _coconut_match_check_2:  #256 (line in Coconut source)

                    return "*"  #256 (line in Coconut source)

            if not _coconut_match_check_2:  #257 (line in Coconut source)
                if TYPE_CHECKING:  #257 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #257 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #257 (line in Coconut source)
                    n = _coconut_sentinel  #257 (line in Coconut source)
                if _coconut_match_args_len == 1:  #257 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #257 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, SpecificField):  #257 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is SpecificField and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, SpecificField, 'SpecificField', 1)  #257 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #257 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_21[0]  #257 (line in Coconut source)
                            if not _coconut_match_kwargs:  #257 (line in Coconut source)
                                _coconut_match_check_2 = True  #257 (line in Coconut source)
                if _coconut_match_check_2:  #257 (line in Coconut source)
                    n = _coconut_match_set_name_n  #257 (line in Coconut source)

                    return str(n)  #257 (line in Coconut source)

            if not _coconut_match_check_2:  #258 (line in Coconut source)
                if TYPE_CHECKING:  #258 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #258 (line in Coconut source)
                    _coconut_match_set_name_begin = _coconut_sentinel  #258 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_sentinel  #258 (line in Coconut source)
                    begin = _coconut_sentinel  #258 (line in Coconut source)
                    end = _coconut_sentinel  #258 (line in Coconut source)
                if _coconut_match_args_len == 1:  #258 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #258 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, RangeField):  #258 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is RangeField and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, RangeField, 'RangeField', 2)  #258 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #258 (line in Coconut source)
                            _coconut_match_set_name_begin = _coconut_match_temp_23[0]  #258 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_23[1]  #258 (line in Coconut source)
                            if not _coconut_match_kwargs:  #258 (line in Coconut source)
                                _coconut_match_check_2 = True  #258 (line in Coconut source)
                if _coconut_match_check_2:  #258 (line in Coconut source)
                    begin = _coconut_match_set_name_begin  #258 (line in Coconut source)
                    end = _coconut_match_set_name_end  #258 (line in Coconut source)

                    return f"{begin}-{end}"  #258 (line in Coconut source)

            if not _coconut_match_check_2:  #259 (line in Coconut source)
                if TYPE_CHECKING:  #259 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #259 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #259 (line in Coconut source)
                    f = _coconut_sentinel  #259 (line in Coconut source)
                if _coconut_match_args_len == 1:  #259 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #259 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Field):  #259 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Field and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, Field, 'Field', 1)  #259 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #259 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_25[0]  #259 (line in Coconut source)
                            if not _coconut_match_kwargs:  #259 (line in Coconut source)
                                _coconut_match_check_2 = True  #259 (line in Coconut source)
                if _coconut_match_check_2:  #259 (line in Coconut source)
                    f = _coconut_match_set_name_f  #259 (line in Coconut source)

                    try:  #259 (line in Coconut source)
                        _coconut_tre_check_0 = _written is _coconut_recursive_func_1  #259 (line in Coconut source)
                    except _coconut.NameError:  #259 (line in Coconut source)
                        _coconut_tre_check_0 = False  #259 (line in Coconut source)
                    if _coconut_tre_check_0:  #259 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(f)  #259 (line in Coconut source)
                        continue  #259 (line in Coconut source)
                    else:  #259 (line in Coconut source)
                        return _coconut_tail_call_of(_written)(f)  #259 (line in Coconut source)


            if not _coconut_match_check_2:  #260 (line in Coconut source)
                if TYPE_CHECKING:  #260 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #260 (line in Coconut source)
                    _coconut_match_set_name_fs = _coconut_sentinel  #260 (line in Coconut source)
                    fs = _coconut_sentinel  #260 (line in Coconut source)
                if _coconut_match_args_len == 1:  #260 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #260 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, ListField):  #260 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is ListField and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, ListField, 'ListField', 1)  #260 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #260 (line in Coconut source)
                            _coconut_match_set_name_fs = _coconut_match_temp_27[0]  #260 (line in Coconut source)
                            if not _coconut_match_kwargs:  #260 (line in Coconut source)
                                _coconut_match_check_2 = True  #260 (line in Coconut source)
                if _coconut_match_check_2:  #260 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #260 (line in Coconut source)

                    return ",".join(map(_written, toList(fs)))  #260 (line in Coconut source)

            if not _coconut_match_check_2:  #261 (line in Coconut source)
                if TYPE_CHECKING:  #261 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #261 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #261 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_sentinel  #261 (line in Coconut source)
                    f = _coconut_sentinel  #261 (line in Coconut source)
                    step = _coconut_sentinel  #261 (line in Coconut source)
                if _coconut_match_args_len == 1:  #261 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #261 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, StepField):  #261 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is StepField and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, StepField, 'StepField', 2)  #261 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #261 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_29[0]  #261 (line in Coconut source)
                            _coconut_match_set_name_step = _coconut_match_temp_29[1]  #261 (line in Coconut source)
                            if not _coconut_match_kwargs:  #261 (line in Coconut source)
                                _coconut_match_check_2 = True  #261 (line in Coconut source)
                if _coconut_match_check_2:  #261 (line in Coconut source)
                    f = _coconut_match_set_name_f  #261 (line in Coconut source)
                    step = _coconut_match_set_name_step  #261 (line in Coconut source)

                    return f"{_written(f)}/{step}"  #261 (line in Coconut source)

            if not _coconut_match_check_2:  #262 (line in Coconut source)
                if TYPE_CHECKING:  #262 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #262 (line in Coconut source)
                    _coconut_match_set_name_specs = _coconut_sentinel  #262 (line in Coconut source)
                    specs = _coconut_sentinel  #262 (line in Coconut source)
                if _coconut_match_args_len == 1:  #262 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #262 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, CronSchedule):  #262 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, CronSchedule, 'CronSchedule', 0, star=True)  #262 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #262 (line in Coconut source)
                            _coconut_match_set_name_specs = _coconut_match_temp_31[0:]  #262 (line in Coconut source)
                            if not _coconut_match_kwargs:  #262 (line in Coconut source)
                                _coconut_match_check_2 = True  #262 (line in Coconut source)
                if _coconut_match_check_2:  #262 (line in Coconut source)
                    specs = _coconut_match_set_name_specs  #262 (line in Coconut source)

                    return " ".join(map(_written, specs))  #262 (line in Coconut source)

            if not _coconut_match_check_2:  #263 (line in Coconut source)
                if TYPE_CHECKING:  #263 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #263 (line in Coconut source)
                    _coconut_match_set_name_command = _coconut_sentinel  #263 (line in Coconut source)
                    command = _coconut_sentinel  #263 (line in Coconut source)
                if _coconut_match_args_len == 1:  #263 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #263 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, CronCommand):  #263 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is CronCommand and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, CronCommand, 'CronCommand', 1)  #263 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #263 (line in Coconut source)
                            _coconut_match_set_name_command = _coconut_match_temp_33[0]  #263 (line in Coconut source)
                            if not _coconut_match_kwargs:  #263 (line in Coconut source)
                                _coconut_match_check_2 = True  #263 (line in Coconut source)
                if _coconut_match_check_2:  #263 (line in Coconut source)
                    command = _coconut_match_set_name_command  #263 (line in Coconut source)

                    return command  #263 (line in Coconut source)

            if not _coconut_match_check_2:  #264 (line in Coconut source)
                if TYPE_CHECKING:  #264 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #264 (line in Coconut source)
                    _coconut_match_set_name_schedule = _coconut_sentinel  #264 (line in Coconut source)
                    _coconut_match_set_name_command = _coconut_sentinel  #264 (line in Coconut source)
                    schedule = _coconut_sentinel  #264 (line in Coconut source)
                    command = _coconut_sentinel  #264 (line in Coconut source)
                if _coconut_match_args_len == 1:  #264 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #264 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, CommandEntry):  #264 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is CommandEntry and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, CommandEntry, 'CommandEntry', 2)  #264 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #264 (line in Coconut source)
                            _coconut_match_set_name_schedule = _coconut_match_temp_35[0]  #264 (line in Coconut source)
                            _coconut_match_set_name_command = _coconut_match_temp_35[1]  #264 (line in Coconut source)
                            if not _coconut_match_kwargs:  #264 (line in Coconut source)
                                _coconut_match_check_2 = True  #264 (line in Coconut source)
                if _coconut_match_check_2:  #264 (line in Coconut source)
                    schedule = _coconut_match_set_name_schedule  #264 (line in Coconut source)
                    command = _coconut_match_set_name_command  #264 (line in Coconut source)

                    return f"{_written(schedule)} {_written(command)}"  #264 (line in Coconut source)

            if not _coconut_match_check_2:  #265 (line in Coconut source)
                if TYPE_CHECKING:  #265 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #265 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #265 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_sentinel  #265 (line in Coconut source)
                    name = _coconut_sentinel  #265 (line in Coconut source)
                    value = _coconut_sentinel  #265 (line in Coconut source)
                if _coconut_match_args_len == 1:  #265 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #265 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, EnvVariable):  #265 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is EnvVariable and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, EnvVariable, 'EnvVariable', 2)  #265 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #265 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_37[0]  #265 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_37[1]  #265 (line in Coconut source)
                            if not _coconut_match_kwargs:  #265 (line in Coconut source)
                                _coconut_match_check_2 = True  #265 (line in Coconut source)
                if _coconut_match_check_2:  #265 (line in Coconut source)
                    name = _coconut_match_set_name_name  #265 (line in Coconut source)
                    value = _coconut_match_set_name_value  #265 (line in Coconut source)

                    return f"{name}={value}"  #265 (line in Coconut source)

            if not _coconut_match_check_2:  #266 (line in Coconut source)
                if TYPE_CHECKING:  #266 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #266 (line in Coconut source)
                    _coconut_match_set_name_entries = _coconut_sentinel  #266 (line in Coconut source)
                    entries = _coconut_sentinel  #266 (line in Coconut source)
                if _coconut_match_args_len == 1:  #266 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #266 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, Crontab):  #266 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is Crontab and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, Crontab, 'Crontab', 1)  #266 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #266 (line in Coconut source)
                            _coconut_match_set_name_entries = _coconut_match_temp_39[0]  #266 (line in Coconut source)
                            if not _coconut_match_kwargs:  #266 (line in Coconut source)
                                _coconut_match_check_2 = True  #266 (line in Coconut source)
                if _coconut_match_check_2:  #266 (line in Coconut source)
                    entries = _coconut_match_set_name_entries  #266 (line in Coconut source)

                    return "\n".join(map(_written, entries))  #266 (line in Coconut source)

            if not _coconut_match_check_2:  #267 (line in Coconut source)
                if TYPE_CHECKING:  #267 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #267 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_sentinel  #267 (line in Coconut source)
                    spec = _coconut_sentinel  #267 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #267 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #267 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_match_temp_40  #267 (line in Coconut source)
                    if not _coconut_match_kwargs:  #267 (line in Coconut source)
                        _coconut_match_check_2 = True  #267 (line in Coconut source)
                if _coconut_match_check_2:  #267 (line in Coconut source)
                    spec = _coconut_match_set_name_spec  #267 (line in Coconut source)

                    try:  #267 (line in Coconut source)
                        _coconut_tre_check_0 = _written is _coconut_recursive_func_1  #267 (line in Coconut source)
                    except _coconut.NameError:  #267 (line in Coconut source)
                        _coconut_tre_check_0 = False  #267 (line in Coconut source)
                    if _coconut_tre_check_0:  #267 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(spec[0])  #267 (line in Coconut source)
                        continue  #267 (line in Coconut source)
                    else:  #267 (line in Coconut source)
                        return _coconut_tail_call_of(_written)(spec[0])  #267 (line in Coconut source)




            if _coconut_match_check_2 is False:  #253 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _written:', _coconut_match_args, _coconut_match_kwargs)  #253 (line in Coconut source)
            return None  #253 (line in Coconut source)

    _coconut_recursive_func_1 = _written  #253 (line in Coconut source)



@_coconut_tco  #270 (line in Coconut source)
def serializeCronSchedule(schedule: CronSchedule) -> str:  #270 (line in Coconut source)
    """
    serializeCronSchedule :: CronSchedule -> Text
    -- as it's written in a crontab, like "0 0 * * 1-5"
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(_written)(schedule)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serializeCronSchedule)  #270 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def serializeCrontab(crontab: Crontab) -> str:  #278 (line in Coconut source)
    """serializeCrontab :: Crontab -> Text"""  #279 (line in Coconut source)
    return _coconut_tail_call_of(_written)(crontab)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serializeCrontab)  #278 (line in Coconut source)


__all__ = [  #283 (line in Coconut source)
    "BaseField",  #284 (line in Coconut source)
    "CronField",  #285 (line in Coconut source)
    "mkSpecificField",  #286 (line in Coconut source)
    "mkRangeField",  #287 (line in Coconut source)
    "mkStepField",  #288 (line in Coconut source)
    "Minutes",  #289 (line in Coconut source)
    "Hours",  #290 (line in Coconut source)
    "DaysOfMonth",  #291 (line in Coconut source)
    "Months",  #292 (line in Coconut source)
    "DaysOfWeek",  #293 (line in Coconut source)
    "mkMinuteSpec",  #294 (line in Coconut source)
    "mkHourSpec",  #295 (line in Coconut source)
    "mkDayOfMonthSpec",  #296 (line in Coconut source)
    "mkMonthSpec",  #297 (line in Coconut source)
    "mkDayOfWeekSpec",  #298 (line in Coconut source)
    "CronSchedule",  #299 (line in Coconut source)
    "everyMinute",  #300 (line in Coconut source)
    "hourly",  #301 (line in Coconut source)
    "daily",  #302 (line in Coconut source)
    "weekly",  #303 (line in Coconut source)
    "monthly",  #304 (line in Coconut source)
    "yearly",  #305 (line in Coconut source)
    "CronCommand",  #306 (line in Coconut source)
    "CrontabEntry",  #307 (line in Coconut source)
    "Crontab",  #308 (line in Coconut source)
    "serializeCronSchedule",  #309 (line in Coconut source)
    "serializeCrontab",  #310 (line in Coconut source)
    "MinuteSpec",  #311 (line in Coconut source)
    "HourSpec",  #312 (line in Coconut source)
    "DayOfMonthSpec",  #313 (line in Coconut source)
    "MonthSpec",  #314 (line in Coconut source)
    "DayOfWeekSpec",  #315 (line in Coconut source)
    "Star",  #316 (line in Coconut source)
    "SpecificField",  #317 (line in Coconut source)
    "RangeField",  #318 (line in Coconut source)
    "Field",  #319 (line in Coconut source)
    "ListField",  #320 (line in Coconut source)
    "StepField",  #321 (line in Coconut source)
    "CommandEntry",  #322 (line in Coconut source)
    "EnvVariable"]  #323 (line in Coconut source)
