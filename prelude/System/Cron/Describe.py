#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe7e6ed5f

# Compiled with Coconut version 3.4.0-post_dev44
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
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

class _Options(_coconut.typing.NamedTuple("_Options", [("twenty_four", 'bool'), ("verbose", 'bool')])):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('twenty_four', 'verbose')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        twenty_four: bool  #29 (line in Coconut source)
        verbose: bool  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (twenty_four, verbose,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    def __new__(cls, twenty_four: bool=False, verbose: bool=False):  #29 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (twenty_four, verbose))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #29 (line in Coconut source)
        _field_defaults = {"twenty_four": __new__.__defaults__[0], "verbose": __new__.__defaults__[1]}  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('twenty_four', 'verbose'))  #29 (line in Coconut source)


class OptionBuilder(_coconut.typing.NamedTuple("OptionBuilder", [("build", '_coconut.typing.Callable[[_Options], _Options]')])):  #32 (line in Coconut source)
    """
    data OptionBuilder
    -- how to describe a schedule: a Monoid, in which later options win
    """  #36 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('build',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        build: _coconut.typing.Callable[[_Options], _Options]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (build,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __mappend__(self, other: OptionBuilder) -> OptionBuilder:  #37 (line in Coconut source)
        return OptionBuilder(  #37 (line in Coconut source)
            _coconut_base_compose(self.build, (other.build, 0, False)))  #38 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    def __mempty__() -> OptionBuilder:  #42 (line in Coconut source)
        return defaultOpts  #42 (line in Coconut source)


#: defaultOpts :: OptionBuilder
#: -- twelveHourFormat and notVerbose

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('build',))  #42 (line in Coconut source)

defaultOpts = OptionBuilder(const(_Options()))  #47 (line in Coconut source)

#: twentyFourHourFormat :: OptionBuilder
twentyFourHourFormat = OptionBuilder(((lambda _coconut_obj: _coconut_obj._replace(twenty_four=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", twenty_four=True)))  #50 (line in Coconut source)

#: twelveHourFormat :: OptionBuilder
twelveHourFormat = OptionBuilder(((lambda _coconut_obj: _coconut_obj._replace(twenty_four=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", twenty_four=False)))  #53 (line in Coconut source)

#: verbose :: OptionBuilder
#: -- says "every hour", "every day", and so on
verbose = OptionBuilder(((lambda _coconut_obj: _coconut_obj._replace(verbose=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", verbose=True)))  #57 (line in Coconut source)

#: notVerbose :: OptionBuilder
notVerbose = OptionBuilder(((lambda _coconut_obj: _coconut_obj._replace(verbose=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", verbose=False)))  #60 (line in Coconut source)


# What to say about each kind of field:


class _Kind(_coconut.typing.NamedTuple("_Kind", [("singular", 'str'), ("plural", 'str'), ("shown", '_coconut.typing.Callable[[int], str]'), ("specific", '(_coconut.typing.Tuple[str, str])'), ("ranged", '(_coconut.typing.Tuple[str, str, str])'), ("several", '(_coconut.typing.Tuple[str, str])'), ("starting", '_coconut.typing.Callable[[int], str]')])):  #66 (line in Coconut source)
    """
    The words for a kind of field, with what goes before and after a value, or
    before, between, and after the ends of a range, or before and after a
    list; and what to say about where steps start, if anything.
    """  #79 (line in Coconut source)


    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('singular', 'plural', 'shown', 'specific', 'ranged', 'several', 'starting')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        singular: str  #66 (line in Coconut source)
        plural: str  #66 (line in Coconut source)
        shown: _coconut.typing.Callable[[int], str]  #66 (line in Coconut source)
        specific: (_coconut.typing.Tuple[str, str])  #66 (line in Coconut source)
        ranged: (_coconut.typing.Tuple[str, str, str])  #66 (line in Coconut source)
        several: (_coconut.typing.Tuple[str, str])  #66 (line in Coconut source)
        starting: _coconut.typing.Callable[[int], str]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (singular, plural, shown, specific, ranged, several, starting,) = _coconut.data_field_getters(7)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('singular', 'plural', 'shown', 'specific', 'ranged', 'several', 'starting'))  #66 (line in Coconut source)

class _coconut_union__Described(_coconut.union_base):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Concrete], _coconut.typing.Type[_Every]], ...]]'  #82 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Described]]'  #82 (line in Coconut source)
    else:  #82 (line in Coconut source)
        _coconut_union_variants = ('_Concrete', '_Every')  #82 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Described'))(_coconut_union__Described)  #82 (line in Coconut source)
class _Concrete(_coconut_union__Described, _coconut.typing.NamedTuple("_Concrete", [("text", 'str')]), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('text',)  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        text: str  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #83 (line in Coconut source)
class _Every(_coconut_union__Described, _coconut.typing.NamedTuple("_Every", [("text", 'str')]), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('text',)  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        text: str  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #84 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    _Described = _Concrete | _Every  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _coconut_union__Described.__union_variants__ = (_Concrete, _Every)  #82 (line in Coconut source)
    _coconut_union__Described.__union__ = _coconut_union__Described  #82 (line in Coconut source)
    _Described = _coconut_union__Described  #82 (line in Coconut source)

_MONTHS = (  #87 (line in Coconut source)
    "January",  #88 (line in Coconut source)
    "February",  #89 (line in Coconut source)
    "March",  #90 (line in Coconut source)
    "April",  #91 (line in Coconut source)
    "May",  #92 (line in Coconut source)
    "June",  #93 (line in Coconut source)
    "July",  #94 (line in Coconut source)
    "August",  #95 (line in Coconut source)
    "September",  #96 (line in Coconut source)
    "October",  #97 (line in Coconut source)
    "November",  #98 (line in Coconut source)
    "December")  #99 (line in Coconut source)
_WEEKDAYS = (  #101 (line in Coconut source)
    "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday")  #102 (line in Coconut source)

_month: _coconut.typing.Callable[[int], str] = lambda n: _MONTHS[min(max(n, 1), 12) - 1]  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)
_weekday: _coconut.typing.Callable[[int], str] = lambda n: _WEEKDAYS[0 if n == 7 else min(max(n, 0), 6)]  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)

_minutes = _Kind(  #108 (line in Coconut source)
    "minute",  #109 (line in Coconut source)
    "minutes",  #110 (line in Coconut source)
    str,  #111 (line in Coconut source)
    ("at", "minutes past the hour"),  #112 (line in Coconut source)
    ("minutes", "through", "past the hour"),  #113 (line in Coconut source)
    ("at", ""),  #114 (line in Coconut source)
    lambda n: f"starting at {n} minutes past the hour" if n else "")  #115 (line in Coconut source)
_days = _Kind(  #117 (line in Coconut source)
    "day",  #118 (line in Coconut source)
    "days",  #119 (line in Coconut source)
    str,  #120 (line in Coconut source)
    ("on day", "of the month"),  #121 (line in Coconut source)
    ("between days", "and", "of the month"),  #122 (line in Coconut source)
    ("on days", "of the month"), lambda n: f"starting on day {n} of the month")  #123 (line in Coconut source)
_months = _Kind(  #125 (line in Coconut source)
    "month", "months", _month, ("only in", ""), ("", "through", ""), ("only in", ""),  #126 (line in Coconut source)
    lambda n: f"{_month(n)} through December" if n != 1 else "")  #127 (line in Coconut source)
_weekdays = _Kind(  #129 (line in Coconut source)
    "day of the week",  #130 (line in Coconut source)
    "days of the week",  #131 (line in Coconut source)
    _weekday,  #132 (line in Coconut source)
    ("only on", ""),  #133 (line in Coconut source)
    ("", "through", ""),  #134 (line in Coconut source)
    ("only on", ""),  #135 (line in Coconut source)
    lambda n: f"{_weekday(n)} through Saturday")  #136 (line in Coconut source)


def _at(twenty_four: bool, minute: int, hour: int) -> str:  #140 (line in Coconut source)
    _coconut_where_half_0 = "AM" if hour < 12 else "PM"  #146 (line in Coconut source)


    return (  #141 (line in Coconut source)
        f"{hour:02}:{minute:02}"  #142 (line in Coconut source)
        if twenty_four  #143 (line in Coconut source)
        else f"{hour % 12 if hour > 12 else hour:02}:{minute:02} {_coconut_where_half_0}")  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #140 (line in Coconut source)


def _hours(twenty_four: bool) -> _Kind:  #149 (line in Coconut source)
    _coconut_where_shown_0 = _coconut_partial(_at, twenty_four, 0)  #153 (line in Coconut source)


# Putting them together:

    return _Kind(  #149 (line in Coconut source)
        "hour", "hours", _coconut_where_shown_0, ("at", ""), ("between", "and", ""), ("at", ""),  #150 (line in Coconut source)
        lambda n: f"starting at {_coconut_where_shown_0(n)}" if n else "")  #151 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hours)  #149 (line in Coconut source)


def _words(*words: str) -> str:  #158 (line in Coconut source)
    return " ".join(filter(None, words))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_words)  #158 (line in Coconut source)


def _listed(xs: T.List[str]) -> str:  #161 (line in Coconut source)
    return (  #162 (line in Coconut source)
        " and ".join(xs)  #163 (line in Coconut source)
        if len(xs) < 3  #164 (line in Coconut source)
        else ", ".join(xs[:-2]) + ", " + " and ".join(xs[-2:]))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listed)  #161 (line in Coconut source)


if TYPE_CHECKING:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def _item(kind: _Kind, field: BaseField) -> str:  #169 (line in Coconut source)
        """One of a list's fields."""  #169 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #169 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.unhandled_data_type(Star, 0)[0] or Star) or _coconut.isinstance(field, _coconut.unhandled_data_type(SpecificField, 1)[0] or SpecificField) or _coconut.isinstance(field, _coconut.unhandled_data_type(RangeField, 2)[0] or RangeField):  #169 (line in Coconut source)
                pass  #169 (line in Coconut source)
            else:  #169 (line in Coconut source)
                _coconut.match_must_be_total(field)  #169 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Star, 'Star', 0)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Star, _coconut.typing.cast(Star, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #172 (line in Coconut source)
        if _coconut.is_instance(field, _coconut_case_instance_0):  #172 (line in Coconut source)
            return "every " + kind.singular  #172 (line in Coconut source)
        if _coconut.isinstance(field, SpecificField):  #173 (line in Coconut source)
            n = _coconut.fields_of(SpecificField)(field)[0]  #173 (line in Coconut source)
            return kind.shown(n)  #173 (line in Coconut source)
        if _coconut.isinstance(field, RangeField):  #174 (line in Coconut source)
            begin = _coconut.fields_of(RangeField)(field)[0]  #174 (line in Coconut source)
            end = _coconut.fields_of(RangeField)(field)[1]  #174 (line in Coconut source)
            return f"{kind.shown(begin)} through {kind.shown(end)}"  #174 (line in Coconut source)


        raise _coconut.NotImplementedError  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    @_coconut_match_params('2 kind, field', {"kind": '_Kind', "field": 'BaseField', "return": 'str'})  #169 (line in Coconut source)
    def _item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)
        """One of a list's fields."""  #169 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #169 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
        if not _coconut_match_check_0:  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #172 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #172 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Star):  #172 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Star, 'Star', 0)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_0 = True  #172 (line in Coconut source)
            if _coconut_match_check_0:  #172 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #172 (line in Coconut source)

                return "every " + kind.singular  #172 (line in Coconut source)

        if not _coconut_match_check_0:  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #173 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, SpecificField):  #173 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[0]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_0 = True  #173 (line in Coconut source)
            if _coconut_match_check_0:  #173 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #173 (line in Coconut source)
                n = _coconut_match_set_name_n  #173 (line in Coconut source)

                return _coconut_tail_call_of(kind.shown)(n)  #173 (line in Coconut source)

        if not _coconut_match_check_0:  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #174 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, RangeField):  #174 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_begin = _coconut_match_temp_5[0]  #174 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_5[1]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #174 (line in Coconut source)
                begin = _coconut_match_set_name_begin  #174 (line in Coconut source)
                end = _coconut_match_set_name_end  #174 (line in Coconut source)

                return f"{kind.shown(begin)} through {kind.shown(end)}"  #174 (line in Coconut source)



        if _coconut_match_check_0 is False:  #169 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _item', _coconut_match_args, _coconut_match_kwargs)  #169 (line in Coconut source)




if TYPE_CHECKING:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    def _describeField(kind: _Kind, field: T.Any) -> _Described:  #177 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #177 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.unhandled_data_type(Star, 0)[0] or Star) or _coconut.isinstance(field, _coconut.unhandled_data_type(SpecificField, 1)[0] or SpecificField) or _coconut.isinstance(field, _coconut.unhandled_data_type(RangeField, 2)[0] or RangeField) or _coconut.isinstance(field, _coconut.unhandled_data_type(Field, 1)[0] or Field) or _coconut.isinstance(field, _coconut.unhandled_data_type(ListField, 1)[0] or ListField) or _coconut.isinstance(field, _coconut.unhandled_data_type(StepField, 2)[0] or StepField):  #177 (line in Coconut source)
                pass  #177 (line in Coconut source)
            else:  #177 (line in Coconut source)
                _coconut.match_must_be_total(field)  #177 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Star, 'Star', 0)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Star, _coconut.typing.cast(Star, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #179 (line in Coconut source)
        if _coconut.is_instance(field, _coconut_case_instance_1):  #179 (line in Coconut source)
            return _Every("every " + kind.singular)  #179 (line in Coconut source)
        if _coconut.isinstance(field, SpecificField):  #180 (line in Coconut source)
            n = _coconut.fields_of(SpecificField)(field)[0]  #180 (line in Coconut source)
            _coconut_case_before_0, _coconut_case_after_0 = kind.specific  #181 (line in Coconut source)
            return _Concrete(_words(_coconut_case_before_0, kind.shown(n), _coconut_case_after_0))  #182 (line in Coconut source)
        if _coconut.isinstance(field, RangeField):  #183 (line in Coconut source)
            begin = _coconut.fields_of(RangeField)(field)[0]  #183 (line in Coconut source)
            end = _coconut.fields_of(RangeField)(field)[1]  #183 (line in Coconut source)
            _coconut_case_before_1, between, _coconut_case_after_1 = kind.ranged  #184 (line in Coconut source)
            return _Concrete(_words(_coconut_case_before_1, kind.shown(begin), between, kind.shown(end), _coconut_case_after_1))  #185 (line in Coconut source)
        if _coconut.isinstance(field, Field):  #186 (line in Coconut source)
            _coconut_case_f_0 = _coconut.fields_of(Field)(field)[0]  #186 (line in Coconut source)
            return _describeField(kind, _coconut_case_f_0)  #186 (line in Coconut source)
        _coconut_case_item_0 = field  #187 (line in Coconut source)
        if _coconut.bool():  #187 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, ListField)  #187 (line in Coconut source)
            _coconut_case_fs_0 = _coconut.fields_of(ListField)(_coconut_case_item_0)[0]  #187 (line in Coconut source)
            if Star() in toList(_coconut_case_fs_0):  #187 (line in Coconut source)
                return _describeField(kind, Star())  #187 (line in Coconut source)
        if _coconut.isinstance(field, ListField):  #188 (line in Coconut source)
            _coconut_case_fs_1 = _coconut_sentinel  #188 (line in Coconut source)
            _coconut_case_before_2, _coconut_case_after_2 = kind.several  #189 (line in Coconut source)
            return _Concrete(_words(_coconut_case_before_2, _listed([_item(kind, f) for f in toList(_coconut_case_fs_1)]), _coconut_case_after_2))  #190 (line in Coconut source)
        if _coconut.isinstance(field, StepField):  #191 (line in Coconut source)
            _coconut_case_f_1 = _coconut_sentinel  #191 (line in Coconut source)
            step = _coconut.fields_of(StepField)(field)[1]  #191 (line in Coconut source)
            return _Concrete(", ".join(filter(None, (  #191 (line in Coconut source)
                f"every {step} {kind.plural}",  #192 (line in Coconut source)
                _start(kind, _coconut_case_f_1)))))  #193 (line in Coconut source)


        raise _coconut.NotImplementedError  #177 (line in Coconut source)
else:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    @_coconut_match_params('2 kind, field', {"kind": '_Kind', "field": 'T.Any', "return": '_Described'})  #177 (line in Coconut source)
    def _describeField(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #177 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #177 (line in Coconut source)
        while True:  #177 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #177 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
            if not _coconut_match_check_1:  #179 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #179 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #179 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Star):  #179 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Star, 'Star', 0)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #179 (line in Coconut source)
                            if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                _coconut_match_check_1 = True  #179 (line in Coconut source)
                if _coconut_match_check_1:  #179 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #179 (line in Coconut source)

                    return _Every("every " + kind.singular)  #179 (line in Coconut source)

            if not _coconut_match_check_1:  #180 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #180 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #180 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #180 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, SpecificField):  #180 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #180 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_9[0]  #180 (line in Coconut source)
                            if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                _coconut_match_check_1 = True  #180 (line in Coconut source)
                if _coconut_match_check_1:  #180 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #180 (line in Coconut source)
                    n = _coconut_match_set_name_n  #180 (line in Coconut source)

                    before, after = kind.specific  #181 (line in Coconut source)
                    return _Concrete(_words(before, kind.shown(n), after))  #182 (line in Coconut source)

            if not _coconut_match_check_1:  #183 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #183 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #183 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #183 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, RangeField):  #183 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #183 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #183 (line in Coconut source)
                            _coconut_match_set_name_begin = _coconut_match_temp_11[0]  #183 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_11[1]  #183 (line in Coconut source)
                            if not _coconut_match_kwargs:  #183 (line in Coconut source)
                                _coconut_match_check_1 = True  #183 (line in Coconut source)
                if _coconut_match_check_1:  #183 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #183 (line in Coconut source)
                    begin = _coconut_match_set_name_begin  #183 (line in Coconut source)
                    end = _coconut_match_set_name_end  #183 (line in Coconut source)

                    before, between, after = kind.ranged  #184 (line in Coconut source)
                    return _Concrete(_words(before, kind.shown(begin), between, kind.shown(end), after))  #185 (line in Coconut source)

            if not _coconut_match_check_1:  #186 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #186 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #186 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Field):  #186 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Field, 'Field', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #186 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_13[0]  #186 (line in Coconut source)
                            if not _coconut_match_kwargs:  #186 (line in Coconut source)
                                _coconut_match_check_1 = True  #186 (line in Coconut source)
                if _coconut_match_check_1:  #186 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #186 (line in Coconut source)
                    f = _coconut_match_set_name_f  #186 (line in Coconut source)

                    try:  #186 (line in Coconut source)
                        _coconut_tre_check_0 = _describeField is _coconut_recursive_func_0  #186 (line in Coconut source)
                    except _coconut.NameError:  #186 (line in Coconut source)
                        _coconut_tre_check_0 = False  #186 (line in Coconut source)
                    if _coconut_tre_check_0:  #186 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(kind, f)  #186 (line in Coconut source)
                        continue  #186 (line in Coconut source)
                    else:  #186 (line in Coconut source)
                        return _coconut_tail_call_of(_describeField)(kind, f)  #186 (line in Coconut source)


            if not _coconut_match_check_1:  #187 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #187 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #187 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, ListField):  #187 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #187 (line in Coconut source)
                            _coconut_match_set_name_fs = _coconut_match_temp_15[0]  #187 (line in Coconut source)
                            if not _coconut_match_kwargs:  #187 (line in Coconut source)
                                _coconut_match_check_1 = True  #187 (line in Coconut source)
                if _coconut_match_check_1:  #187 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #187 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #187 (line in Coconut source)
                    if Star() in toList(fs):  #187 (line in Coconut source)

                        try:  #187 (line in Coconut source)
                            _coconut_tre_check_0 = _describeField is _coconut_recursive_func_0  #187 (line in Coconut source)
                        except _coconut.NameError:  #187 (line in Coconut source)
                            _coconut_tre_check_0 = False  #187 (line in Coconut source)
                        if _coconut_tre_check_0:  #187 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(kind, Star())  #187 (line in Coconut source)
                            continue  #187 (line in Coconut source)
                        else:  #187 (line in Coconut source)
                            return _coconut_tail_call_of(_describeField)(kind, Star())  #187 (line in Coconut source)

                    else:  #187 (line in Coconut source)
                        _coconut_match_check_1 = False  #187 (line in Coconut source)

            if not _coconut_match_check_1:  #188 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #188 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #188 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #188 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, ListField):  #188 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #188 (line in Coconut source)
                            _coconut_match_set_name_fs = _coconut_match_temp_17[0]  #188 (line in Coconut source)
                            if not _coconut_match_kwargs:  #188 (line in Coconut source)
                                _coconut_match_check_1 = True  #188 (line in Coconut source)
                if _coconut_match_check_1:  #188 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #188 (line in Coconut source)
                    fs = _coconut_match_set_name_fs  #188 (line in Coconut source)

                    before, after = kind.several  #189 (line in Coconut source)
                    return _Concrete(_words(before, _listed([_item(kind, f) for f in toList(fs)]), after))  #190 (line in Coconut source)

            if not _coconut_match_check_1:  #191 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #191 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #191 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #191 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, StepField):  #191 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, StepField, 'StepField', 2)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #191 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_19[0]  #191 (line in Coconut source)
                            _coconut_match_set_name_step = _coconut_match_temp_19[1]  #191 (line in Coconut source)
                            if not _coconut_match_kwargs:  #191 (line in Coconut source)
                                _coconut_match_check_1 = True  #191 (line in Coconut source)
                if _coconut_match_check_1:  #191 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #191 (line in Coconut source)
                    f = _coconut_match_set_name_f  #191 (line in Coconut source)
                    step = _coconut_match_set_name_step  #191 (line in Coconut source)

                    return _Concrete(", ".join(filter(None, (  #191 (line in Coconut source)
                        f"every {step} {kind.plural}",  #192 (line in Coconut source)
                        _start(kind, f)))))  #193 (line in Coconut source)



            if _coconut_match_check_1 is False:  #177 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _describeField', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)
            return None  #177 (line in Coconut source)

    _coconut_recursive_func_0 = _describeField  #177 (line in Coconut source)



if TYPE_CHECKING:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    def _start(kind: _Kind, field: BaseField) -> str:  #197 (line in Coconut source)
        """Where a step field's steps are."""  #197 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #197 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.unhandled_data_type(Star, 0)[0] or Star) or _coconut.isinstance(field, _coconut.unhandled_data_type(SpecificField, 1)[0] or SpecificField) or _coconut.isinstance(field, _coconut.unhandled_data_type(RangeField, 2)[0] or RangeField):  #197 (line in Coconut source)
                pass  #197 (line in Coconut source)
            else:  #197 (line in Coconut source)
                _coconut.match_must_be_total(field)  #197 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Star, 'Star', 0)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #202 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Star, _coconut.typing.cast(Star, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #200 (line in Coconut source)
        if _coconut.is_instance(field, _coconut_case_instance_2):  #200 (line in Coconut source)
            return ""  #200 (line in Coconut source)
        if _coconut.isinstance(field, SpecificField):  #201 (line in Coconut source)
            n = _coconut.fields_of(SpecificField)(field)[0]  #201 (line in Coconut source)
            return kind.starting(n)  #201 (line in Coconut source)
        if _coconut.isinstance(field, RangeField):  #202 (line in Coconut source)
            f = field  #202 (line in Coconut source)
            return _describeField(kind, f).text  #202 (line in Coconut source)


        raise _coconut.NotImplementedError  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    @_coconut_match_params('2 kind, field', {"kind": '_Kind', "field": 'BaseField', "return": 'str'})  #197 (line in Coconut source)
    def _start(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)
        """Where a step field's steps are."""  #197 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        if not _coconut_match_check_2:  #200 (line in Coconut source)
            if _coconut_match_args_len == 2:  #200 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Star):  #200 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Star, 'Star', 0)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_2 = True  #200 (line in Coconut source)
            if _coconut_match_check_2:  #200 (line in Coconut source)

                return ""  #200 (line in Coconut source)

        if not _coconut_match_check_2:  #201 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #201 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #201 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, SpecificField):  #201 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #201 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_23[0]  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_2 = True  #201 (line in Coconut source)
            if _coconut_match_check_2:  #201 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #201 (line in Coconut source)
                n = _coconut_match_set_name_n  #201 (line in Coconut source)

                return _coconut_tail_call_of(kind.starting)(n)  #201 (line in Coconut source)

        if not _coconut_match_check_2:  #202 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #202 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, RangeField):  #202 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_24  #202 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_25  #202 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #202 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_2 = True  #202 (line in Coconut source)
            if _coconut_match_check_2:  #202 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #202 (line in Coconut source)
                f = _coconut_match_set_name_f  #202 (line in Coconut source)

                return _describeField(kind, f).text  #202 (line in Coconut source)



        if _coconut_match_check_2 is False:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _start', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)




if TYPE_CHECKING:  #205 (line in Coconut source)
    def _describeTime(twenty_four: bool, minute: CronField, hour: CronField) -> T.List[_Described]:  #205 (line in Coconut source)
        """What to say about the minutes and hours together."""  #205 (line in Coconut source)

        _coconut_case_fields_13 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Field, 'Field', 1)  # type: _coconut_matched_fields  #216 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #216 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #216 (line in Coconut source)
        if _coconut.isinstance(minute, Field) and _coconut.isinstance(hour, Field) and _coconut.bool():  #208 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Field)(minute)[0]  #208 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, SpecificField)  #208 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(Field)(hour)[0]  #208 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, SpecificField)  #208 (line in Coconut source)
            _coconut_case_m_0 = _coconut.fields_of(SpecificField)(_coconut_case_item_1)[0]  #208 (line in Coconut source)
            _coconut_case_h_0 = _coconut.fields_of(SpecificField)(_coconut_case_item_2)[0]  #208 (line in Coconut source)
            return [_Concrete("at " + _at(twenty_four, _coconut_case_m_0, _coconut_case_h_0)),]  #209 (line in Coconut source)
        if _coconut.isinstance(minute, Field) and _coconut.isinstance(hour, Field) and _coconut.bool():  #210 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(Field)(minute)[0]  #210 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, RangeField)  #210 (line in Coconut source)
            _coconut_case_item_4 = _coconut.fields_of(Field)(hour)[0]  #210 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, SpecificField)  #210 (line in Coconut source)
            begin = _coconut.fields_of(RangeField)(_coconut_case_item_3)[0]  #210 (line in Coconut source)
            end = _coconut.fields_of(RangeField)(_coconut_case_item_3)[1]  #210 (line in Coconut source)
            _coconut_case_h_1 = _coconut.fields_of(SpecificField)(_coconut_case_item_4)[0]  #210 (line in Coconut source)
            return [  #211 (line in Coconut source)
                _Concrete(  #212 (line in Coconut source)
                    f"every minute between {_at(twenty_four, begin, _coconut_case_h_1)} and {_at(twenty_four, end, _coconut_case_h_1)}"),]  #213 (line in Coconut source)
        if _coconut.isinstance(minute, Field) and _coconut.isinstance(hour,  #218 (line in Coconut source)
            ListField) and _coconut.bool():  #219 (line in Coconut source)
            hs = _coconut_sentinel  #216 (line in Coconut source)
            _coconut_case_item_5 = _coconut.fields_of(Field)(minute)[0]  #218 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, SpecificField)  #218 (line in Coconut source)
            _coconut_case_m_1 = _coconut.fields_of(SpecificField)(_coconut_case_item_5)[0]  #218 (line in Coconut source)
            if Star() not in toList(hs):  #219 (line in Coconut source)
                return [_Concrete("at " + _listed([_hourAt(twenty_four, _coconut_case_m_1, h) for h in toList(hs)])),]  #221 (line in Coconut source)
        return [  #222 (line in Coconut source)
            _Concrete(_describeField(_minutes, minute).text),  #223 (line in Coconut source)
            _describeField(_hours(twenty_four), hour)]  #224 (line in Coconut source)


else:  #205 (line in Coconut source)
    @_coconut_match_params('0 twenty_four, minute, hour', {"twenty_four": 'bool', "minute": 'CronField', "hour": 'CronField', "return": 'T.List[_Described]'})  #205 (line in Coconut source)
    def _describeTime(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)
        """What to say about the minutes and hours together."""  #205 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
        if not _coconut_match_check_3:  #208 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("twenty_four" not in _coconut_match_kwargs):  #208 (line in Coconut source)
                _coconut_match_set_name_twenty_four = _coconut_match_args[0]  #208 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #208 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2]  #208 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_27, Field)) and (_coconut.isinstance(_coconut_match_temp_28, Field)):  #208 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Field, 'Field', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Field, 'Field', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                    if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_30 is not None):  #208 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_29[0]  #208 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_30[0]  #208 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_31, SpecificField)) and (_coconut.isinstance(_coconut_match_temp_32, SpecificField)):  #208 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                            if (_coconut_match_temp_33 is not None) and (_coconut_match_temp_34 is not None):  #208 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_33[0]  #208 (line in Coconut source)
                                _coconut_match_set_name_h = _coconut_match_temp_34[0]  #208 (line in Coconut source)
                                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                                    _coconut_match_check_3 = True  #208 (line in Coconut source)
            if _coconut_match_check_3:  #208 (line in Coconut source)
                twenty_four = _coconut_match_set_name_twenty_four  #208 (line in Coconut source)
                m = _coconut_match_set_name_m  #208 (line in Coconut source)
                h = _coconut_match_set_name_h  #208 (line in Coconut source)

                return [_Concrete("at " + _at(twenty_four, m, h)),]  #209 (line in Coconut source)

        if not _coconut_match_check_3:  #210 (line in Coconut source)
            if not TYPE_CHECKING:  #210 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Field)) if _coconut_match_args_len == 3 else False  #210 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #210 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("twenty_four" not in _coconut_match_kwargs):  #210 (line in Coconut source)
                    _coconut_match_set_name_twenty_four = _coconut_match_args[0]  #210 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1]  #210 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[2]  #210 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_35, Field)) and (_coconut.isinstance(_coconut_match_temp_36, Field)):  #210 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, Field, 'Field', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Field, 'Field', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                        if (_coconut_match_temp_37 is not None) and (_coconut_match_temp_38 is not None):  #210 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_temp_37[0]  #210 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_temp_38[0]  #210 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_39, RangeField)) and (_coconut.isinstance(_coconut_match_temp_40, SpecificField)):  #210 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, RangeField, 'RangeField', 2)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                                if (_coconut_match_temp_41 is not None) and (_coconut_match_temp_42 is not None):  #210 (line in Coconut source)
                                    _coconut_match_set_name_begin = _coconut_match_temp_41[0]  #210 (line in Coconut source)
                                    _coconut_match_set_name_end = _coconut_match_temp_41[1]  #210 (line in Coconut source)
                                    _coconut_match_set_name_h = _coconut_match_temp_42[0]  #210 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #210 (line in Coconut source)
                                        _coconut_match_check_3 = True  #210 (line in Coconut source)
                if _coconut_match_check_3:  #210 (line in Coconut source)
                    twenty_four = _coconut_match_set_name_twenty_four  #210 (line in Coconut source)
                    begin = _coconut_match_set_name_begin  #210 (line in Coconut source)
                    end = _coconut_match_set_name_end  #210 (line in Coconut source)
                    h = _coconut_match_set_name_h  #210 (line in Coconut source)

                    return [_Concrete(  #212 (line in Coconut source)
                            f"every minute between {_at(twenty_four, begin, h)} and {_at(twenty_four, end, h)}"),]  #213 (line in Coconut source)

        if not _coconut_match_check_3:  #216 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #216 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("twenty_four" not in _coconut_match_kwargs):  #216 (line in Coconut source)
                    _coconut_match_set_name_twenty_four = _coconut_match_args[0]  #216 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1]  #216 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[2]  #216 (line in Coconut source)
                    if (  #216 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_43,  #217 (line in Coconut source)
                        Field)) and (_coconut.isinstance(_coconut_match_temp_44, ListField)):  #218 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_43, Field, 'Field', 1)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, ListField, 'ListField', 1)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                        if (_coconut_match_temp_45 is not None) and (_coconut_match_temp_46 is not None):  #216 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut_match_temp_45[0]  #216 (line in Coconut source)
                            _coconut_match_set_name_hs = _coconut_match_temp_46[0]  #216 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_47, SpecificField):  #216 (line in Coconut source)
                                _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                                if _coconut_match_temp_48 is not None:  #216 (line in Coconut source)
                                    _coconut_match_set_name_m = _coconut_match_temp_48[0]  #216 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                                        _coconut_match_check_3 = True  #216 (line in Coconut source)
                if _coconut_match_check_3:  #216 (line in Coconut source)
                    twenty_four = _coconut_match_set_name_twenty_four  #216 (line in Coconut source)
                    m = _coconut_match_set_name_m  #216 (line in Coconut source)
                    hs = _coconut_match_set_name_hs  #216 (line in Coconut source)
                    if Star() not in toList(hs):  #219 (line in Coconut source)

                        return [_Concrete("at " + _listed([_hourAt(twenty_four, m, h) for h in toList(hs)])),]  #221 (line in Coconut source)
                    else:  #219 (line in Coconut source)
                        _coconut_match_check_3 = False  #216 (line in Coconut source)

        if not _coconut_match_check_3:  #222 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("twenty_four" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("minute" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("hour" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("twenty_four")  #222 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("minute")  #222 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("hour")  #222 (line in Coconut source)
                _coconut_match_set_name_twenty_four = _coconut_match_temp_49  #222 (line in Coconut source)
                _coconut_match_set_name_minute = _coconut_match_temp_50  #222 (line in Coconut source)
                _coconut_match_set_name_hour = _coconut_match_temp_51  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_3 = True  #222 (line in Coconut source)
            if _coconut_match_check_3:  #222 (line in Coconut source)
                twenty_four = _coconut_match_set_name_twenty_four  #222 (line in Coconut source)
                minute = _coconut_match_set_name_minute  #222 (line in Coconut source)
                hour = _coconut_match_set_name_hour  #222 (line in Coconut source)

                return [_Concrete(_describeField(_minutes, minute).text),  #223 (line in Coconut source)
                    _describeField(_hours(twenty_four), hour)]  #224 (line in Coconut source)



        if _coconut_match_check_3 is False:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _describeTime', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)




if TYPE_CHECKING:  #228 (line in Coconut source)
    @_coconut_tco  #228 (line in Coconut source)
    def _hourAt(twenty_four: bool, minute: int, hour: BaseField) -> str:  #228 (line in Coconut source)
        """One of a list of hours, with a minute."""  #228 (line in Coconut source)

        _coconut_case_fields_21 = _coconut_match_fields(None, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
        if _coconut.isinstance(hour, SpecificField):  #231 (line in Coconut source)
            h = _coconut.fields_of(SpecificField)(hour)[0]  #231 (line in Coconut source)
            return _at(twenty_four, minute, h)  #231 (line in Coconut source)
        hours = hour  #232 (line in Coconut source)
        return _words(  #232 (line in Coconut source)
            _describeField(_minutes, SpecificField(minute)).text,  #233 (line in Coconut source)
            _describeField(_hours(twenty_four), hours).text)  #234 (line in Coconut source)


else:  #228 (line in Coconut source)
    @_coconut_tco  #228 (line in Coconut source)
    @_coconut_match_params('3 twenty_four, minute, hour', {"twenty_four": 'bool', "minute": 'int', "hour": 'BaseField', "return": 'str'})  #228 (line in Coconut source)
    def _hourAt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)
        """One of a list of hours, with a minute."""  #228 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #228 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
        if not _coconut_match_check_4:  #231 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("twenty_four" not in _coconut_match_kwargs) and ("minute" not in _coconut_match_kwargs):  #231 (line in Coconut source)
                _coconut_match_set_name_twenty_four = _coconut_match_args[0]  #231 (line in Coconut source)
                _coconut_match_set_name_minute = _coconut_match_args[1]  #231 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2]  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, SpecificField):  #231 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, SpecificField, 'SpecificField', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #231 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_53[0]  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_4 = True  #231 (line in Coconut source)
            if _coconut_match_check_4:  #231 (line in Coconut source)
                twenty_four = _coconut_match_set_name_twenty_four  #231 (line in Coconut source)
                minute = _coconut_match_set_name_minute  #231 (line in Coconut source)
                h = _coconut_match_set_name_h  #231 (line in Coconut source)

                return _coconut_tail_call_of(_at)(twenty_four, minute, h)  #231 (line in Coconut source)

        if not _coconut_match_check_4:  #232 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("twenty_four" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("minute" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("hours" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("twenty_four")  #232 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("minute")  #232 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("hours")  #232 (line in Coconut source)
                _coconut_match_set_name_twenty_four = _coconut_match_temp_54  #232 (line in Coconut source)
                _coconut_match_set_name_minute = _coconut_match_temp_55  #232 (line in Coconut source)
                _coconut_match_set_name_hours = _coconut_match_temp_56  #232 (line in Coconut source)
                if not _coconut_match_kwargs:  #232 (line in Coconut source)
                    _coconut_match_check_4 = True  #232 (line in Coconut source)
            if _coconut_match_check_4:  #232 (line in Coconut source)
                twenty_four = _coconut_match_set_name_twenty_four  #232 (line in Coconut source)
                minute = _coconut_match_set_name_minute  #232 (line in Coconut source)
                hours = _coconut_match_set_name_hours  #232 (line in Coconut source)

                return _coconut_tail_call_of(_words)(  #232 (line in Coconut source)
                    _describeField(_minutes, SpecificField(minute)).text,  #233 (line in Coconut source)
                    _describeField(_hours(twenty_four), hours).text)  #234 (line in Coconut source)



        if _coconut_match_check_4 is False:  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hourAt', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)




def describe(options: OptionBuilder, schedule: CronSchedule) -> str:  #238 (line in Coconut source)
    """
    describe :: OptionBuilder -> CronSchedule -> String
    """  #241 (line in Coconut source)
    chosen = options.build(_Options())  #242 (line in Coconut source)
    always = [  #243 (line in Coconut source)
        *_describeTime(  #244 (line in Coconut source)
            chosen.twenty_four, schedule.minute.minuteSpec, schedule.hour.hourSpec),  #245 (line in Coconut source)
        _describeField(_days, schedule.dayOfMonth.dayOfMonthSpec),  #247 (line in Coconut source)
        _describeField(_weekdays, schedule.dayOfWeek.dayOfWeekSpec)]  #248 (line in Coconut source)
    month = _describeField(_months, schedule.month.monthSpec)  #250 (line in Coconut source)
    said = [  #251 (line in Coconut source)
        *(x.text for x in always if chosen.verbose or (isinstance)(x, _Concrete)),  #252 (line in Coconut source)
        *(x.text for x in [month,] if (isinstance)(x, _Concrete))]  #253 (line in Coconut source)
    text = ", ".join(said)  #255 (line in Coconut source)
    return text[:1].upper() + text[1:]  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(describe)  #238 (line in Coconut source)


__all__ = [  #259 (line in Coconut source)
    "OptionBuilder",  #260 (line in Coconut source)
    "defaultOpts",  #261 (line in Coconut source)
    "twentyFourHourFormat",  #262 (line in Coconut source)
    "twelveHourFormat",  #263 (line in Coconut source)
    "verbose",  #264 (line in Coconut source)
    "notVerbose",  #265 (line in Coconut source)
    "describe"]  #266 (line in Coconut source)
