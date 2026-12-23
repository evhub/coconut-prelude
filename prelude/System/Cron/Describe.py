#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x80d586

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/System/Cron/Describe.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Cron.Describe (from the cron package): schedules in words.

    schedule = fromRight(None, parseCronSchedule("*/5 9-17 * * 1-5"))
    describe(defaultOpts, schedule) == (
        "Every 5 minutes, between 09:00 AM and 05:00 PM, Monday through Friday"
    )
    describe(twentyFourHourFormat <> verbose, schedule)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.Data.List.NonEmpty import toList  #13 (line in Coconut source)
from prelude.System.Cron.Types import BaseField  #14 (line in Coconut source)
from prelude.System.Cron.Types import CronField  #14 (line in Coconut source)
from prelude.System.Cron.Types import CronSchedule  #14 (line in Coconut source)
from prelude.System.Cron.Types import Field  #14 (line in Coconut source)
from prelude.System.Cron.Types import ListField  #14 (line in Coconut source)
from prelude.System.Cron.Types import RangeField  #14 (line in Coconut source)
from prelude.System.Cron.Types import SpecificField  #14 (line in Coconut source)
from prelude.System.Cron.Types import Star  #14 (line in Coconut source)
from prelude.System.Cron.Types import StepField  #14 (line in Coconut source)


# Options:

class _Options(_coconut.typing.NamedTuple("_Options", [("twenty_four", 'bool'), ("verbose", 'bool')])):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('twenty_four', 'verbose')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        twenty_four: bool  #21 (line in Coconut source)
        verbose: bool  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (twenty_four, verbose,) = _coconut.data_field_getters(2)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    def __new__(cls, twenty_four: bool=False, verbose: bool=False):  #21 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (twenty_four, verbose))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #21 (line in Coconut source)
        _field_defaults = {"twenty_four": __new__.__defaults__[0], "verbose": __new__.__defaults__[1]}  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('twenty_four', 'verbose'))  #21 (line in Coconut source)


class OptionBuilder(_coconut.typing.NamedTuple("OptionBuilder", [("build", '_coconut.typing.Callable[[_Options], _Options]')])):  #24 (line in Coconut source)
    """
    data OptionBuilder
    -- how to describe a schedule: a Monoid, in which later options win
    """  #28 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('build',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        build: _coconut.typing.Callable[[_Options], _Options]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (build,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    def __mappend__(self, other: OptionBuilder) -> OptionBuilder:  #29 (line in Coconut source)
        return OptionBuilder(_coconut_base_compose(self.build, (other.build, 0, False)))  #29 (line in Coconut source)


    @staticmethod  #31 (line in Coconut source)
    def __mempty__() -> OptionBuilder:  #32 (line in Coconut source)
        return defaultOpts  #32 (line in Coconut source)


#: defaultOpts :: OptionBuilder
#: -- twelveHourFormat and notVerbose

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('build',))  #32 (line in Coconut source)

defaultOpts = OptionBuilder(const(_Options()))  #37 (line in Coconut source)

#: twentyFourHourFormat :: OptionBuilder
twentyFourHourFormat = OptionBuilder(((lambda _coconut_obj: _coconut_obj._replace(twenty_four=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", twenty_four=True)))  #40 (line in Coconut source)

#: twelveHourFormat :: OptionBuilder
twelveHourFormat = OptionBuilder(((lambda _coconut_obj: _coconut_obj._replace(twenty_four=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", twenty_four=False)))  #43 (line in Coconut source)

#: verbose :: OptionBuilder
#: -- says "every hour", "every day", and so on
verbose = OptionBuilder(((lambda _coconut_obj: _coconut_obj._replace(verbose=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", verbose=True)))  #47 (line in Coconut source)

#: notVerbose :: OptionBuilder
notVerbose = OptionBuilder(((lambda _coconut_obj: _coconut_obj._replace(verbose=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", verbose=False)))  #50 (line in Coconut source)


# What to say about each kind of field:


class _Kind(_coconut.typing.NamedTuple("_Kind", [("singular", 'str'), ("plural", 'str'), ("shown", '_coconut.typing.Callable[[int], str]'), ("specific", '(_coconut.typing.Tuple[str, str])'), ("ranged", '(_coconut.typing.Tuple[str, str, str])'), ("several", '(_coconut.typing.Tuple[str, str])'), ("starting", '_coconut.typing.Callable[[int], str]')])):  #56 (line in Coconut source)
    """
    The words for a kind of field, with what goes before and after a value, or
    before, between, and after the ends of a range, or before and after a
    list; and what to say about where steps start, if anything.
    """  #69 (line in Coconut source)


    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('singular', 'plural', 'shown', 'specific', 'ranged', 'several', 'starting')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        singular: str  #56 (line in Coconut source)
        plural: str  #56 (line in Coconut source)
        shown: _coconut.typing.Callable[[int], str]  #56 (line in Coconut source)
        specific: (_coconut.typing.Tuple[str, str])  #56 (line in Coconut source)
        ranged: (_coconut.typing.Tuple[str, str, str])  #56 (line in Coconut source)
        several: (_coconut.typing.Tuple[str, str])  #56 (line in Coconut source)
        starting: _coconut.typing.Callable[[int], str]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (singular, plural, shown, specific, ranged, several, starting,) = _coconut.data_field_getters(7)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('singular', 'plural', 'shown', 'specific', 'ranged', 'several', 'starting'))  #56 (line in Coconut source)

class _coconut_union__Described(_coconut.union_base):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Concrete], _coconut.typing.Type[_Every]], ...]]'  #72 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Described]]'  #72 (line in Coconut source)
    else:  #72 (line in Coconut source)
        _coconut_union_variants = ('_Concrete', '_Every')  #72 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Described'))(_coconut_union__Described)  #72 (line in Coconut source)
class _Concrete(_coconut_union__Described, _coconut.typing.NamedTuple("_Concrete", [("text", 'str')]), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('text',)  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        text: str  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #73 (line in Coconut source)
class _Every(_coconut_union__Described, _coconut.typing.NamedTuple("_Every", [("text", 'str')]), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('text',)  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        text: str  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #74 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    _Described = _Concrete | _Every  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    _coconut_union__Described.__union_variants__ = (_Concrete, _Every)  #72 (line in Coconut source)
    _coconut_union__Described.__union__ = _coconut_union__Described  #72 (line in Coconut source)
    _Described = _coconut_union__Described  #72 (line in Coconut source)

_MONTHS = (  #77 (line in Coconut source)
    "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November",  #78 (line in Coconut source)
    "December")  #79 (line in Coconut source)
_WEEKDAYS = ("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")  #81 (line in Coconut source)

_month: _coconut.typing.Callable[[int], str] = lambda n: _MONTHS[min(max(n, 1), 12) - 1]  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)
_weekday: _coconut.typing.Callable[[int], str] = lambda n: _WEEKDAYS[0 if n == 7 else min(max(n, 0), 6)]  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)

_minutes = _Kind(  #86 (line in Coconut source)
    "minute", "minutes", str, ("at", "minutes past the hour"), ("minutes", "through", "past the hour"), ("at", ""),  #87 (line in Coconut source)
    lambda n: f"starting at {n} minutes past the hour" if n else "")  #88 (line in Coconut source)
_days = _Kind(  #90 (line in Coconut source)
    "day", "days", str, ("on day", "of the month"), ("between days", "and", "of the month"),  #91 (line in Coconut source)
    ("on days", "of the month"), lambda n: f"starting on day {n} of the month")  #92 (line in Coconut source)
_months = _Kind(  #94 (line in Coconut source)
    "month", "months", _month, ("only in", ""), ("", "through", ""), ("only in", ""),  #95 (line in Coconut source)
    lambda n: f"{_month(n)} through December" if n != 1 else "")  #96 (line in Coconut source)
_weekdays = _Kind(  #98 (line in Coconut source)
    "day of the week", "days of the week", _weekday, ("only on", ""), ("", "through", ""), ("only on", ""),  #99 (line in Coconut source)
    lambda n: f"{_weekday(n)} through Saturday")  #100 (line in Coconut source)


def _at(twenty_four: bool, minute: int, hour: int) -> str:  #104 (line in Coconut source)
    _coconut_where_half_0 = "AM" if hour < 12 else "PM"  #106 (line in Coconut source)


    return f"{hour:02}:{minute:02}" if twenty_four else f"{hour % 12 if hour > 12 else hour:02}:{minute:02} {_coconut_where_half_0}"  #105 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #104 (line in Coconut source)


def _hours(twenty_four: bool) -> _Kind:  #109 (line in Coconut source)
    _coconut_where_shown_0 = _coconut_partial(_at, twenty_four, 0)  #113 (line in Coconut source)


# Putting them together:

    return _Kind(  #109 (line in Coconut source)
        "hour", "hours", _coconut_where_shown_0, ("at", ""), ("between", "and", ""), ("at", ""),  #110 (line in Coconut source)
        lambda n: f"starting at {_coconut_where_shown_0(n)}" if n else "")  #111 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hours)  #109 (line in Coconut source)


def _words(*words: str) -> str:  #118 (line in Coconut source)
    return " ".join(filter(None, words))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_words)  #118 (line in Coconut source)


def _listed(xs: T.List[str]) -> str:  #121 (line in Coconut source)
    return " and ".join(xs) if len(xs) < 3 else ", ".join(xs[:-2]) + ", " + " and ".join(xs[-2:])  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listed)  #121 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _item(kind: _Kind, field: BaseField) -> str:  #125 (line in Coconut source)
        """One of a list's fields."""  #125 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Star, 'Star', 0)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Star, _coconut.typing.cast(Star, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #128 (line in Coconut source)
        if _coconut.is_instance(field, _coconut_case_instance_0):  #128 (line in Coconut source)
            return "every " + kind.singular  #128 (line in Coconut source)
        if _coconut.isinstance(field, SpecificField):  #129 (line in Coconut source)
            n = _coconut.fields_of(SpecificField)(field)[0]  #129 (line in Coconut source)
            return kind.shown(n)  #129 (line in Coconut source)
        if _coconut.isinstance(field, RangeField):  #130 (line in Coconut source)
            begin = _coconut.fields_of(RangeField)(field)[0]  #130 (line in Coconut source)
            end = _coconut.fields_of(RangeField)(field)[1]  #130 (line in Coconut source)
            return f"{kind.shown(begin)} through {kind.shown(end)}"  #130 (line in Coconut source)


        raise _coconut.NotImplementedError  #125 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(kind: _Kind, field: BaseField) -> None:  #125 (line in Coconut source)
        if _coconut.isinstance(field, _coconut.unhandled_data_type(Star, 0)[0] or Star) or _coconut.isinstance(field, _coconut.unhandled_data_type(SpecificField, 1)[0] or SpecificField) or _coconut.isinstance(field, _coconut.unhandled_data_type(RangeField, 2)[0] or RangeField):  #125 (line in Coconut source)
            pass  #125 (line in Coconut source)
        else:  #125 (line in Coconut source)
            _coconut.match_must_be_total(field)  #125 (line in Coconut source)

else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('2 kind, field', {"kind": '_Kind', "field": 'BaseField', "return": 'str'})  #126 (line in Coconut source)
    def _item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """One of a list's fields."""  #125 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #128 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Star):  #128 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Star, 'Star', 0)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #128 (line in Coconut source)

                return "every " + kind.singular  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, SpecificField):  #129 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #129 (line in Coconut source)
                n = _coconut_match_set_name_n  #129 (line in Coconut source)

                return _coconut_tail_call_of(kind.shown)(n)  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #130 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, RangeField):  #130 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_begin = _coconut_match_temp_5[0]  #130 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_5[1]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #130 (line in Coconut source)
                begin = _coconut_match_set_name_begin  #130 (line in Coconut source)
                end = _coconut_match_set_name_end  #130 (line in Coconut source)

                return f"{kind.shown(begin)} through {kind.shown(end)}"  #130 (line in Coconut source)



        if _coconut_match_check_0 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _item:', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




if TYPE_CHECKING:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def _describeField(kind: _Kind, field: T.Any) -> _Described:  #133 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Star, 'Star', 0)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #147 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Star, _coconut.typing.cast(Star, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #135 (line in Coconut source)
        if _coconut.is_instance(field, _coconut_case_instance_1):  #135 (line in Coconut source)
            return _Every("every " + kind.singular)  #135 (line in Coconut source)
        if _coconut.isinstance(field, SpecificField):  #136 (line in Coconut source)
            n = _coconut.fields_of(SpecificField)(field)[0]  #136 (line in Coconut source)
            _coconut_case_before_0, _coconut_case_after_0 = kind.specific  #137 (line in Coconut source)
            return _Concrete(_words(_coconut_case_before_0, kind.shown(n), _coconut_case_after_0))  #138 (line in Coconut source)
        if _coconut.isinstance(field, RangeField):  #139 (line in Coconut source)
            begin = _coconut.fields_of(RangeField)(field)[0]  #139 (line in Coconut source)
            end = _coconut.fields_of(RangeField)(field)[1]  #139 (line in Coconut source)
            _coconut_case_before_1, between, _coconut_case_after_1 = kind.ranged  #140 (line in Coconut source)
            return _Concrete(_words(_coconut_case_before_1, kind.shown(begin), between, kind.shown(end), _coconut_case_after_1))  #141 (line in Coconut source)
        if _coconut.isinstance(field, Field):  #142 (line in Coconut source)
            _coconut_case_f_0 = _coconut.fields_of(Field)(field)[0]  #142 (line in Coconut source)
            return _describeField(kind, _coconut_case_f_0)  #142 (line in Coconut source)
        _coconut_case_item_0 = field  #143 (line in Coconut source)
        if _coconut.bool():  #143 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, ListField)  #143 (line in Coconut source)
            _coconut_case_fs_0 = _coconut.fields_of(ListField)(_coconut_case_item_0)[0]  #143 (line in Coconut source)
            if Star() in toList(_coconut_case_fs_0):  #143 (line in Coconut source)
                return _describeField(kind, Star())  #143 (line in Coconut source)
        if _coconut.isinstance(field, ListField):  #144 (line in Coconut source)
            _coconut_case_fs_1 = _coconut_sentinel  #144 (line in Coconut source)
            _coconut_case_before_2, _coconut_case_after_2 = kind.several  #145 (line in Coconut source)
            return _Concrete(_words(_coconut_case_before_2, _listed([_item(kind, f) for f in toList(_coconut_case_fs_1)]), _coconut_case_after_2))  #146 (line in Coconut source)
        if _coconut.isinstance(field, StepField):  #147 (line in Coconut source)
            _coconut_case_f_1 = _coconut_sentinel  #147 (line in Coconut source)
            step = _coconut.fields_of(StepField)(field)[1]  #147 (line in Coconut source)
            return _Concrete(", ".join(filter(None, (  #147 (line in Coconut source)
                f"every {step} {kind.plural}",  #148 (line in Coconut source)
                _start(kind, _coconut_case_f_1)))))  #149 (line in Coconut source)


        raise _coconut.NotImplementedError  #133 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(kind: _Kind, field: T.Any) -> None:  #133 (line in Coconut source)
        if _coconut.isinstance(field, _coconut.unhandled_data_type(Star, 0)[0] or Star) or _coconut.isinstance(field, _coconut.unhandled_data_type(SpecificField, 1)[0] or SpecificField) or _coconut.isinstance(field, _coconut.unhandled_data_type(RangeField, 2)[0] or RangeField) or _coconut.isinstance(field, _coconut.unhandled_data_type(Field, 1)[0] or Field) or _coconut.isinstance(field, _coconut.unhandled_data_type(ListField, 1)[0] or ListField) or _coconut.isinstance(field, _coconut.unhandled_data_type(StepField, 2)[0] or StepField):  #133 (line in Coconut source)
            pass  #133 (line in Coconut source)
        else:  #133 (line in Coconut source)
            _coconut.match_must_be_total(field)  #133 (line in Coconut source)

else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('2 kind, field', {"kind": '_Kind', "field": 'T.Any', "return": '_Described'})  #134 (line in Coconut source)
    def _describeField(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #133 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #133 (line in Coconut source)
        while True:  #133 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #133 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
            if not _coconut_match_check_1:  #135 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #135 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #135 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #135 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Star):  #135 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Star, 'Star', 0)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #135 (line in Coconut source)
                            if not _coconut_match_kwargs:  #135 (line in Coconut source)
                                _coconut_match_check_1 = True  #135 (line in Coconut source)
                if _coconut_match_check_1:  #135 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #135 (line in Coconut source)

                    return _Every("every " + kind.singular)  #135 (line in Coconut source)

            if not _coconut_match_check_1:  #136 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #136 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #136 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #136 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, SpecificField):  #136 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #136 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_9[0]  #136 (line in Coconut source)
                            if not _coconut_match_kwargs:  #136 (line in Coconut source)
                                _coconut_match_check_1 = True  #136 (line in Coconut source)
                if _coconut_match_check_1:  #136 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #136 (line in Coconut source)
                    n = _coconut_match_set_name_n  #136 (line in Coconut source)

                    before, after = kind.specific  #137 (line in Coconut source)
                    return _Concrete(_words(before, kind.shown(n), after))  #138 (line in Coconut source)

            if not _coconut_match_check_1:  #139 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #139 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, RangeField):  #139 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #139 (line in Coconut source)
                            _coconut_match_set_name_begin = _coconut_match_temp_11[0]  #139 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_11[1]  #139 (line in Coconut source)
                            if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                _coconut_match_check_1 = True  #139 (line in Coconut source)
                if _coconut_match_check_1:  #139 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #139 (line in Coconut source)
                    begin = _coconut_match_set_name_begin  #139 (line in Coconut source)
                    end = _coconut_match_set_name_end  #139 (line in Coconut source)

                    before, between, after = kind.ranged  #140 (line in Coconut source)
                    return _Concrete(_words(before, kind.shown(begin), between, kind.shown(end), after))  #141 (line in Coconut source)

            if not _coconut_match_check_1:  #142 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #142 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #142 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Field):  #142 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Field, 'Field', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #142 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_13[0]  #142 (line in Coconut source)
                            if not _coconut_match_kwargs:  #142 (line in Coconut source)
                                _coconut_match_check_1 = True  #142 (line in Coconut source)
                if _coconut_match_check_1:  #142 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #142 (line in Coconut source)
                    f = _coconut_match_set_name_f  #142 (line in Coconut source)

                    try:  #142 (line in Coconut source)
                        _coconut_tre_check_0 = _describeField is _coconut_recursive_func_0  #142 (line in Coconut source)
                    except _coconut.NameError:  #142 (line in Coconut source)
                        _coconut_tre_check_0 = False  #142 (line in Coconut source)
                    if _coconut_tre_check_0:  #142 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(kind, f)  #142 (line in Coconut source)
                        continue  #142 (line in Coconut source)
                    else:  #142 (line in Coconut source)
                        return _coconut_tail_call_of(_describeField)(kind, f)  #142 (line in Coconut source)


            if not _coconut_match_check_1:  #143 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #143 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #143 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #143 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, ListField):  #143 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #143 (line in Coconut source)
                            _coconut_match_set_name_fs = _coconut_match_temp_15[0]  #143 (line in Coconut source)
                            if not _coconut_match_kwargs:  #143 (line in Coconut source)
                                _coconut_match_check_1 = True  #143 (line in Coconut source)
                if _coconut_match_check_1:  #143 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #143 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #143 (line in Coconut source)
                    if Star() in toList(fs):  #143 (line in Coconut source)

                        try:  #143 (line in Coconut source)
                            _coconut_tre_check_0 = _describeField is _coconut_recursive_func_0  #143 (line in Coconut source)
                        except _coconut.NameError:  #143 (line in Coconut source)
                            _coconut_tre_check_0 = False  #143 (line in Coconut source)
                        if _coconut_tre_check_0:  #143 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(kind, Star())  #143 (line in Coconut source)
                            continue  #143 (line in Coconut source)
                        else:  #143 (line in Coconut source)
                            return _coconut_tail_call_of(_describeField)(kind, Star())  #143 (line in Coconut source)

                    else:  #143 (line in Coconut source)
                        _coconut_match_check_1 = False  #143 (line in Coconut source)

            if not _coconut_match_check_1:  #144 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #144 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #144 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #144 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, ListField):  #144 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #144 (line in Coconut source)
                            _coconut_match_set_name_fs = _coconut_match_temp_17[0]  #144 (line in Coconut source)
                            if not _coconut_match_kwargs:  #144 (line in Coconut source)
                                _coconut_match_check_1 = True  #144 (line in Coconut source)
                if _coconut_match_check_1:  #144 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #144 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #144 (line in Coconut source)

                    before, after = kind.several  #145 (line in Coconut source)
                    return _Concrete(_words(before, _listed([_item(kind, f) for f in toList(fs)]), after))  #146 (line in Coconut source)

            if not _coconut_match_check_1:  #147 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #147 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #147 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #147 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, StepField):  #147 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #147 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_19[0]  #147 (line in Coconut source)
                            _coconut_match_set_name_step = _coconut_match_temp_19[1]  #147 (line in Coconut source)
                            if not _coconut_match_kwargs:  #147 (line in Coconut source)
                                _coconut_match_check_1 = True  #147 (line in Coconut source)
                if _coconut_match_check_1:  #147 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #147 (line in Coconut source)
                    f = _coconut_match_set_name_f  #147 (line in Coconut source)
                    step = _coconut_match_set_name_step  #147 (line in Coconut source)

                    return _Concrete(", ".join(filter(None, (  #147 (line in Coconut source)
                        f"every {step} {kind.plural}",  #148 (line in Coconut source)
                        _start(kind, f)))))  #149 (line in Coconut source)



            if _coconut_match_check_1 is False:  #133 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _describeField:', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)
            return None  #133 (line in Coconut source)

    _coconut_recursive_func_0 = _describeField  #133 (line in Coconut source)



if TYPE_CHECKING:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def _start(kind: _Kind, field: BaseField) -> str:  #153 (line in Coconut source)
        """Where a step field's steps are."""  #153 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, Star, 'Star', 0)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Star, _coconut.typing.cast(Star, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #156 (line in Coconut source)
        if _coconut.is_instance(field, _coconut_case_instance_2):  #156 (line in Coconut source)
            return ""  #156 (line in Coconut source)
        if _coconut.isinstance(field, SpecificField):  #157 (line in Coconut source)
            n = _coconut.fields_of(SpecificField)(field)[0]  #157 (line in Coconut source)
            return kind.starting(n)  #157 (line in Coconut source)
        if _coconut.isinstance(field, RangeField):  #158 (line in Coconut source)
            f = field  #158 (line in Coconut source)
            return _describeField(kind, f).text  #158 (line in Coconut source)


        raise _coconut.NotImplementedError  #153 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(kind: _Kind, field: BaseField) -> None:  #153 (line in Coconut source)
        if _coconut.isinstance(field, _coconut.unhandled_data_type(Star, 0)[0] or Star) or _coconut.isinstance(field, _coconut.unhandled_data_type(SpecificField, 1)[0] or SpecificField) or _coconut.isinstance(field, _coconut.unhandled_data_type(RangeField, 2)[0] or RangeField):  #153 (line in Coconut source)
            pass  #153 (line in Coconut source)
        else:  #153 (line in Coconut source)
            _coconut.match_must_be_total(field)  #153 (line in Coconut source)

else:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    @_coconut_match_params('2 kind, field', {"kind": '_Kind', "field": 'BaseField', "return": 'str'})  #154 (line in Coconut source)
    def _start(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)
        """Where a step field's steps are."""  #153 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        if not _coconut_match_check_2:  #156 (line in Coconut source)
            if _coconut_match_args_len == 2:  #156 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Star):  #156 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Star, 'Star', 0)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)

                return ""  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #157 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #157 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, SpecificField):  #157 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_23[0]  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_2 = True  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #157 (line in Coconut source)
                n = _coconut_match_set_name_n  #157 (line in Coconut source)

                return _coconut_tail_call_of(kind.starting)(n)  #157 (line in Coconut source)

        if not _coconut_match_check_2:  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #158 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, RangeField):  #158 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_24  #158 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_25  #158 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_2 = True  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #158 (line in Coconut source)
                f = _coconut_match_set_name_f  #158 (line in Coconut source)

                return _describeField(kind, f).text  #158 (line in Coconut source)



        if _coconut_match_check_2 is False:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _start:', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)




if TYPE_CHECKING:  #161 (line in Coconut source)
    def _describeTime(twenty_four: bool, minute: CronField, hour: CronField) -> T.List[_Described]:  #161 (line in Coconut source)
        """What to say about the minutes and hours together."""  #161 (line in Coconut source)

        _coconut_case_fields_13 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        if _coconut.isinstance(minute, Field) and _coconut.isinstance(hour, Field) and _coconut.bool():  #164 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Field)(minute)[0]  #164 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, SpecificField)  #164 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(Field)(hour)[0]  #164 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, SpecificField)  #164 (line in Coconut source)
            _coconut_case_m_0 = _coconut.fields_of(SpecificField)(_coconut_case_item_1)[0]  #164 (line in Coconut source)
            _coconut_case_h_0 = _coconut.fields_of(SpecificField)(_coconut_case_item_2)[0]  #164 (line in Coconut source)
            return [_Concrete("at " + _at(twenty_four, _coconut_case_m_0, _coconut_case_h_0)),]  #165 (line in Coconut source)
        if _coconut.isinstance(minute, Field) and _coconut.isinstance(hour, Field) and _coconut.bool():  #166 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(Field)(minute)[0]  #166 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, RangeField)  #166 (line in Coconut source)
            _coconut_case_item_4 = _coconut.fields_of(Field)(hour)[0]  #166 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, SpecificField)  #166 (line in Coconut source)
            begin = _coconut.fields_of(RangeField)(_coconut_case_item_3)[0]  #166 (line in Coconut source)
            end = _coconut.fields_of(RangeField)(_coconut_case_item_3)[1]  #166 (line in Coconut source)
            _coconut_case_h_1 = _coconut.fields_of(SpecificField)(_coconut_case_item_4)[0]  #166 (line in Coconut source)
            return [_Concrete(f"every minute between {_at(twenty_four, begin, _coconut_case_h_1)} and {_at(twenty_four, end, _coconut_case_h_1)}"),]  #167 (line in Coconut source)
        if _coconut.isinstance(minute, Field) and _coconut.isinstance(hour, ListField) and _coconut.bool():  #168 (line in Coconut source)
            hs = _coconut_sentinel  #168 (line in Coconut source)
            _coconut_case_item_5 = _coconut.fields_of(Field)(minute)[0]  #168 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, SpecificField)  #168 (line in Coconut source)
            _coconut_case_m_1 = _coconut.fields_of(SpecificField)(_coconut_case_item_5)[0]  #168 (line in Coconut source)
            if Star() not in toList(hs):  #168 (line in Coconut source)
                return [_Concrete("at " + _listed([_hourAt(twenty_four, _coconut_case_m_1, h) for h in toList(hs)])),]  #169 (line in Coconut source)
        _coconut_case_minute_0 = _coconut_case_hour_0 = _coconut_sentinel  #170 (line in Coconut source)
        return [  #170 (line in Coconut source)
            _Concrete(_describeField(_minutes, _coconut_case_minute_0).text), _describeField(_hours(twenty_four), _coconut_case_hour_0)]  #171 (line in Coconut source)


else:  #161 (line in Coconut source)
    @_coconut_match_params('0 twenty_four, minute, hour', {"twenty_four": 'bool', "minute": 'CronField', "hour": 'CronField', "return": 'T.List[_Described]'})  #161 (line in Coconut source)
    def _describeTime(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)
        """What to say about the minutes and hours together."""  #161 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        if not _coconut_match_check_3:  #164 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("twenty_four" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                _coconut_match_set_name_twenty_four = _coconut_match_args[0]  #164 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #164 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2]  #164 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_27, Field)) and (_coconut.isinstance(_coconut_match_temp_28, Field)):  #164 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Field, 'Field', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Field, 'Field', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_30 is not None):  #164 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_29[0]  #164 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_30[0]  #164 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_31, SpecificField)) and (_coconut.isinstance(_coconut_match_temp_32, SpecificField)):  #164 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                            if (_coconut_match_temp_33 is not None) and (_coconut_match_temp_34 is not None):  #164 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_33[0]  #164 (line in Coconut source)
                                _coconut_match_set_name_h = _coconut_match_temp_34[0]  #164 (line in Coconut source)
                                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                                    _coconut_match_check_3 = True  #164 (line in Coconut source)
            if _coconut_match_check_3:  #164 (line in Coconut source)
                twenty_four = _coconut_match_set_name_twenty_four  #164 (line in Coconut source)
                m = _coconut_match_set_name_m  #164 (line in Coconut source)
                h = _coconut_match_set_name_h  #164 (line in Coconut source)

                return [_Concrete("at " + _at(twenty_four, m, h)),]  #165 (line in Coconut source)

        if not _coconut_match_check_3:  #166 (line in Coconut source)
            if not TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Field)) if _coconut_match_args_len == 3 else False  #166 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #166 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("twenty_four" not in _coconut_match_kwargs):  #166 (line in Coconut source)
                    _coconut_match_set_name_twenty_four = _coconut_match_args[0]  #166 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1]  #166 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[2]  #166 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_35, Field)) and (_coconut.isinstance(_coconut_match_temp_36, Field)):  #166 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, Field, 'Field', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Field, 'Field', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                        if (_coconut_match_temp_37 is not None) and (_coconut_match_temp_38 is not None):  #166 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_temp_37[0]  #166 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_temp_38[0]  #166 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_39, RangeField)) and (_coconut.isinstance(_coconut_match_temp_40, SpecificField)):  #166 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                                if (_coconut_match_temp_41 is not None) and (_coconut_match_temp_42 is not None):  #166 (line in Coconut source)
                                    _coconut_match_set_name_begin = _coconut_match_temp_41[0]  #166 (line in Coconut source)
                                    _coconut_match_set_name_end = _coconut_match_temp_41[1]  #166 (line in Coconut source)
                                    _coconut_match_set_name_h = _coconut_match_temp_42[0]  #166 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #166 (line in Coconut source)
                                        _coconut_match_check_3 = True  #166 (line in Coconut source)
                if _coconut_match_check_3:  #166 (line in Coconut source)
                    twenty_four = _coconut_match_set_name_twenty_four  #166 (line in Coconut source)
                    begin = _coconut_match_set_name_begin  #166 (line in Coconut source)
                    end = _coconut_match_set_name_end  #166 (line in Coconut source)
                    h = _coconut_match_set_name_h  #166 (line in Coconut source)

                    return [_Concrete(f"every minute between {_at(twenty_four, begin, h)} and {_at(twenty_four, end, h)}"),]  #167 (line in Coconut source)

        if not _coconut_match_check_3:  #168 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #168 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("twenty_four" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                    _coconut_match_set_name_twenty_four = _coconut_match_args[0]  #168 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1]  #168 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[2]  #168 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_43, Field)) and (_coconut.isinstance(_coconut_match_temp_44, ListField)):  #168 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_43, Field, 'Field', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                        if (_coconut_match_temp_45 is not None) and (_coconut_match_temp_46 is not None):  #168 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut_match_temp_45[0]  #168 (line in Coconut source)
                            _coconut_match_set_name_hs = _coconut_match_temp_46[0]  #168 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_47, SpecificField):  #168 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                                if _coconut_match_temp_48 is not None:  #168 (line in Coconut source)
                                    _coconut_match_set_name_m = _coconut_match_temp_48[0]  #168 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #168 (line in Coconut source)
                                        _coconut_match_check_3 = True  #168 (line in Coconut source)
                if _coconut_match_check_3:  #168 (line in Coconut source)
                    twenty_four = _coconut_match_set_name_twenty_four  #168 (line in Coconut source)
                    m = _coconut_match_set_name_m  #168 (line in Coconut source)
                    hs = _coconut_match_set_name_hs  #168 (line in Coconut source)
                    if Star() not in toList(hs):  #168 (line in Coconut source)

                        return [_Concrete("at " + _listed([_hourAt(twenty_four, m, h) for h in toList(hs)])),]  #169 (line in Coconut source)
                    else:  #168 (line in Coconut source)
                        _coconut_match_check_3 = False  #168 (line in Coconut source)

        if not _coconut_match_check_3:  #170 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("twenty_four" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("minute" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("hour" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("twenty_four")  #170 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("minute")  #170 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("hour")  #170 (line in Coconut source)
                _coconut_match_set_name_twenty_four = _coconut_match_temp_49  #170 (line in Coconut source)
                _coconut_match_set_name_minute = _coconut_match_temp_50  #170 (line in Coconut source)
                _coconut_match_set_name_hour = _coconut_match_temp_51  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_3 = True  #170 (line in Coconut source)
            if _coconut_match_check_3:  #170 (line in Coconut source)
                twenty_four = _coconut_match_set_name_twenty_four  #170 (line in Coconut source)
                minute = _coconut_match_set_name_minute  #170 (line in Coconut source)
                hour = _coconut_match_set_name_hour  #170 (line in Coconut source)

                return [_Concrete(_describeField(_minutes, minute).text), _describeField(_hours(twenty_four), hour)]  #171 (line in Coconut source)



        if _coconut_match_check_3 is False:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _describeTime:', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)




if TYPE_CHECKING:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def _hourAt(twenty_four: bool, minute: int, hour: BaseField) -> str:  #175 (line in Coconut source)
        """One of a list of hours, with a minute."""  #175 (line in Coconut source)

        _coconut_case_fields_21 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        if _coconut.isinstance(hour, SpecificField):  #178 (line in Coconut source)
            h = _coconut.fields_of(SpecificField)(hour)[0]  #178 (line in Coconut source)
            return _at(twenty_four, minute, h)  #178 (line in Coconut source)
        hours = hour  #179 (line in Coconut source)
        return _words(  #179 (line in Coconut source)
            _describeField(_minutes, SpecificField(minute)).text, _describeField(_hours(twenty_four), hours).text)  #180 (line in Coconut source)


else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('3 twenty_four, minute, hour', {"twenty_four": 'bool', "minute": 'int', "hour": 'BaseField', "return": 'str'})  #176 (line in Coconut source)
    def _hourAt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """One of a list of hours, with a minute."""  #175 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        if not _coconut_match_check_4:  #178 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("twenty_four" not in _coconut_match_kwargs) and ("minute" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                _coconut_match_set_name_twenty_four = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_set_name_minute = _coconut_match_args[1]  #178 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2]  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, SpecificField):  #178 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #178 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_53[0]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_4 = True  #178 (line in Coconut source)
            if _coconut_match_check_4:  #178 (line in Coconut source)
                twenty_four = _coconut_match_set_name_twenty_four  #178 (line in Coconut source)
                minute = _coconut_match_set_name_minute  #178 (line in Coconut source)
                h = _coconut_match_set_name_h  #178 (line in Coconut source)

                return _coconut_tail_call_of(_at)(twenty_four, minute, h)  #178 (line in Coconut source)

        if not _coconut_match_check_4:  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("twenty_four" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("minute" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("hours" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("twenty_four")  #179 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("minute")  #179 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("hours")  #179 (line in Coconut source)
                _coconut_match_set_name_twenty_four = _coconut_match_temp_54  #179 (line in Coconut source)
                _coconut_match_set_name_minute = _coconut_match_temp_55  #179 (line in Coconut source)
                _coconut_match_set_name_hours = _coconut_match_temp_56  #179 (line in Coconut source)
                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                    _coconut_match_check_4 = True  #179 (line in Coconut source)
            if _coconut_match_check_4:  #179 (line in Coconut source)
                twenty_four = _coconut_match_set_name_twenty_four  #179 (line in Coconut source)
                minute = _coconut_match_set_name_minute  #179 (line in Coconut source)
                hours = _coconut_match_set_name_hours  #179 (line in Coconut source)

                return _coconut_tail_call_of(_words)(  #179 (line in Coconut source)
                    _describeField(_minutes, SpecificField(minute)).text, _describeField(_hours(twenty_four), hours).text)  #180 (line in Coconut source)



        if _coconut_match_check_4 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hourAt:', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




def describe(options: OptionBuilder, schedule: CronSchedule) -> str:  #184 (line in Coconut source)
    """
    describe :: OptionBuilder -> CronSchedule -> String
    """  #187 (line in Coconut source)
    chosen = options.build(_Options())  #188 (line in Coconut source)
    always = [  #189 (line in Coconut source)
        *_describeTime(chosen.twenty_four, schedule.minute.minuteSpec, schedule.hour.hourSpec),  #190 (line in Coconut source)
        _describeField(_days, schedule.dayOfMonth.dayOfMonthSpec),  #191 (line in Coconut source)
        _describeField(_weekdays, schedule.dayOfWeek.dayOfWeekSpec)]  #192 (line in Coconut source)
    month = _describeField(_months, schedule.month.monthSpec)  #194 (line in Coconut source)
    said = [  #195 (line in Coconut source)
        *(x.text for x in always if chosen.verbose or (isinstance)(x, _Concrete)),  #196 (line in Coconut source)
        *(x.text for x in [month,] if (isinstance)(x, _Concrete))]  #197 (line in Coconut source)
    text = ", ".join(said)  #199 (line in Coconut source)
    return text[:1].upper() + text[1:]  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(describe)  #184 (line in Coconut source)


__all__ = [  #203 (line in Coconut source)
    "OptionBuilder",  #204 (line in Coconut source)
    "defaultOpts",  #205 (line in Coconut source)
    "twentyFourHourFormat",  #206 (line in Coconut source)
    "twelveHourFormat",  #207 (line in Coconut source)
    "verbose",  #208 (line in Coconut source)
    "notVerbose",  #209 (line in Coconut source)
    "describe"]  #210 (line in Coconut source)
