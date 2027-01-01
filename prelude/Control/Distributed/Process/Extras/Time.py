#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcdc7d3b6

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/Control/Distributed/Process/Extras/Time.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.Extras.Time (the distributed-process-extras
package): intervals of time, with their units.

    from prelude.Control.Distributed.Process.Extras.Time import asTimeout, seconds, milliSeconds

    asTimeout(seconds(2) + milliSeconds(5)) == 2_005_000
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



from prelude.base.types import error  #10 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #11 (line in Coconut source)

class Days(_coconut.collections.namedtuple("Days", ())):  #13 (line in Coconut source)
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

class Hours(_coconut.collections.namedtuple("Hours", ())):  #14 (line in Coconut source)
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

class Minutes(_coconut.collections.namedtuple("Minutes", ())):  #15 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ()  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

class Seconds(_coconut.collections.namedtuple("Seconds", ())):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ()  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

class Millis(_coconut.collections.namedtuple("Millis", ())):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ()  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

class Micros(_coconut.collections.namedtuple("Micros", ())):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ()  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)


#: data TimeUnit = Days | Hours | Minutes | Seconds | Millis | Micros
if TYPE_CHECKING:  #21 (line in Coconut source)
    TimeUnit = _coconut.TypeAliasType("TimeUnit", '_coconut.typing.Union[Days, Hours, Minutes, Seconds, Millis, Micros]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    TimeUnit = _coconut_type_alias('TimeUnit', '_coconut.typing.Union[Days, Hours, Minutes, Seconds, Millis, Micros]', _coconut.globals())  #21 (line in Coconut source)



if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_TimeInterval(_coconut.data_ops, _coconut.NamedTuple("TimeInterval", [("unit", 'TimeUnit'), ("count", 'int')])):  #24 (line in Coconut source)
        pass  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_data_fields_TimeInterval = _coconut.NamedTuple("TimeInterval", [("unit", 'TimeUnit'), ("count", 'int')])  #24 (line in Coconut source)
class TimeInterval(_coconut_data_fields_TimeInterval):  #24 (line in Coconut source)
    """
    data TimeInterval = TimeInterval TimeUnit Int
    """  #27 (line in Coconut source)

    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('unit', 'count')  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        unit: TimeUnit  #24 (line in Coconut source)
        count: int  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unit, count,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    @_coconut_tco  #29 (line in Coconut source)
    def __add__(self, other: TimeInterval) -> TimeInterval:  #29 (line in Coconut source)
        return _coconut_tail_call_of(microSeconds)(asTimeout(self) + asTimeout(other))  #30 (line in Coconut source)


    @_coconut_tco  #32 (line in Coconut source)
    def __sub__(self, other: TimeInterval) -> TimeInterval:  #32 (line in Coconut source)
        return _coconut_tail_call_of(microSeconds)(asTimeout(self) - asTimeout(other))  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __abs__(self) -> TimeInterval:  #35 (line in Coconut source)
        return _coconut_tail_call_of(microSeconds)(abs(asTimeout(self)))  #35 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unit', 'count'))  #35 (line in Coconut source)

class _coconut_union_AnyDelay(_coconut.union_base):  #38 (line in Coconut source)
    """
    data Delay = Delay TimeInterval | Infinity | NoDelay
    """  #41 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    if TYPE_CHECKING:  #38 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Delay], _coconut.typing.Type[Infinity], _coconut.typing.Type[NoDelay]], ...]]'  #38 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyDelay]]'  #38 (line in Coconut source)
    else:  #38 (line in Coconut source)
        _coconut_union_variants = ('Delay', 'Infinity', 'NoDelay')  #38 (line in Coconut source)

    if TYPE_CHECKING:  #47 (line in Coconut source)
        def __add__(self: AnyDelay, other: AnyDelay) -> AnyDelay:  # pyright: ignore[reportGeneralTypeIssues]  #47 (line in Coconut source)

            if _coconut.isinstance(self, NoDelay):  #49 (line in Coconut source)
                _coconut_case_y_0 = other  #49 (line in Coconut source)
                return _coconut_case_y_0  #49 (line in Coconut source)
            if _coconut.isinstance(other, NoDelay):  #50 (line in Coconut source)
                _coconut_case_x_0 = self  #50 (line in Coconut source)
                return _coconut_case_x_0  #50 (line in Coconut source)
            if _coconut.isinstance(self, Delay) and _coconut.isinstance(other, Delay):  #51 (line in Coconut source)
                _coconut_case_x_1 = self.interval  #51 (line in Coconut source)
                _coconut_case_y_1 = other.interval  #51 (line in Coconut source)
                return Delay(_coconut_case_x_1 + _coconut_case_y_1)  #51 (line in Coconut source)
            return Infinity()  #52 (line in Coconut source)


    else:  #47 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'AnyDelay', "return": 'AnyDelay'}, classdict=_coconut.locals())  #47 (line in Coconut source)
        def __add__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #47 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #47 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #47 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #47 (line in Coconut source)
            if not _coconut_match_check_0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #49 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, NoDelay):  #49 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is NoDelay and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, NoDelay, 'NoDelay', 0)  #49 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_1  #49 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #49 (line in Coconut source)
                            if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                _coconut_match_check_0 = True  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    y = _coconut_match_set_name_y  #49 (line in Coconut source)

                    return y  #49 (line in Coconut source)

            if not _coconut_match_check_0:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #50 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, NoDelay):  #50 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is NoDelay and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, NoDelay, 'NoDelay', 0)  #50 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    x = _coconut_match_set_name_x  #50 (line in Coconut source)

                    return x  #50 (line in Coconut source)

            if not _coconut_match_check_0:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 2:  #51 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #51 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_5, Delay)) and (_coconut.isinstance(_coconut_match_temp_6, Delay)):  #51 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Delay and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Delay, 'Delay', 1)  #51 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Delay and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Delay, 'Delay', 1)  #51 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #51 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #51 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_8[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    x = _coconut_match_set_name_x  #51 (line in Coconut source)
                    y = _coconut_match_set_name_y  #51 (line in Coconut source)

                    return Delay(x + y)  #51 (line in Coconut source)

            if not _coconut_match_check_0:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
                if _coconut_match_args_len == 2:  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_0 = True  #52 (line in Coconut source)
                if _coconut_match_check_0:  #52 (line in Coconut source)

                    return Infinity()  #52 (line in Coconut source)



            if _coconut_match_check_0 is False:  #47 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __add__', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #38 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyDelay = _coconut.class_named(_coconut_py_str('AnyDelay'))(_coconut_union_AnyDelay)  #38 (line in Coconut source)
class Delay(_coconut_union_AnyDelay, _coconut.NamedTuple("Delay", [("interval", 'TimeInterval')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('interval',)  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        interval: TimeInterval  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interval,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interval',))  #42 (line in Coconut source)
class Infinity(_coconut_union_AnyDelay, _coconut.collections.namedtuple("Infinity", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class NoDelay(_coconut_union_AnyDelay, _coconut.collections.namedtuple("NoDelay", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    AnyDelay: _coconut.typing.TypeAlias = Delay | Infinity | NoDelay  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    _coconut_union_AnyDelay.__union_variants__ = (Delay, Infinity, NoDelay)  #38 (line in Coconut source)
    _coconut_union_AnyDelay.__union__ = _coconut_union_AnyDelay  #38 (line in Coconut source)
    AnyDelay = _coconut_union_AnyDelay  #38 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    def timeToMicros(unit: TimeUnit, n: int) -> int:  #55 (line in Coconut source)
        """
    timeToMicros :: TimeUnit -> Int -> Int
    """  #55 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #55 (line in Coconut source)
            if _coconut.isinstance(unit, Micros) or _coconut.isinstance(unit, Millis) or _coconut.isinstance(unit, Seconds) or _coconut.isinstance(unit, Minutes) or _coconut.isinstance(unit, Hours) or _coconut.isinstance(unit, Days):  #55 (line in Coconut source)
                pass  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                _coconut.match_must_be_total(unit)  #55 (line in Coconut source)
        if _coconut.isinstance(unit, Micros):  #60 (line in Coconut source)
            return n  #60 (line in Coconut source)
        if _coconut.isinstance(unit, Millis):  #61 (line in Coconut source)
            return n * 1000  #61 (line in Coconut source)
        if _coconut.isinstance(unit, Seconds):  #62 (line in Coconut source)
            return n * 1000000  #62 (line in Coconut source)
        if _coconut.isinstance(unit, Minutes):  #63 (line in Coconut source)
            return n * 60000000  #63 (line in Coconut source)
        if _coconut.isinstance(unit, Hours):  #64 (line in Coconut source)
            return n * 3600000000  #64 (line in Coconut source)
        if _coconut.isinstance(unit, Days):  #65 (line in Coconut source)
            return n * 86400000000  #65 (line in Coconut source)


        raise _coconut.NotImplementedError  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    @_coconut_match_params('1 unit, n', {"unit": 'TimeUnit', "n": 'int', "return": 'int'})  #55 (line in Coconut source)
    def timeToMicros(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """
    timeToMicros :: TimeUnit -> Int -> Int
    """  #55 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #55 (line in Coconut source)
        if not _coconut_match_check_1:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #60 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Micros):  #60 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Micros and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, Micros, 'Micros', 0)  #60 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_10  #60 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                n = _coconut_match_set_name_n  #60 (line in Coconut source)

                return n  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #61 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Millis):  #61 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Millis and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Millis, 'Millis', 0)  #61 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_13  #61 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                n = _coconut_match_set_name_n  #61 (line in Coconut source)

                return n * 1000  #61 (line in Coconut source)

        if not _coconut_match_check_1:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #62 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Seconds):  #62 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Seconds and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, Seconds, 'Seconds', 0)  #62 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_16  #62 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                n = _coconut_match_set_name_n  #62 (line in Coconut source)

                return n * 1000000  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #63 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Minutes):  #63 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Minutes and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, Minutes, 'Minutes', 0)  #63 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_19  #63 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                n = _coconut_match_set_name_n  #63 (line in Coconut source)

                return n * 60000000  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #64 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Hours):  #64 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Hours and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, Hours, 'Hours', 0)  #64 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_22  #64 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                n = _coconut_match_set_name_n  #64 (line in Coconut source)

                return n * 3600000000  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #65 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Days):  #65 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Days and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, Days, 'Days', 0)  #65 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_25  #65 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                n = _coconut_match_set_name_n  #65 (line in Coconut source)

                return n * 86400000000  #65 (line in Coconut source)



        if _coconut_match_check_1 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def timeToMicros', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




@_coconut_tco  #68 (line in Coconut source)
def asTimeout(interval: TimeInterval) -> int:  #68 (line in Coconut source)
    """
    asTimeout :: TimeInterval -> Int
    -- in microseconds, which is what other functions want
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(timeToMicros)(interval.unit, interval.count)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTimeout)  #68 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def after(n: int, unit: TimeUnit) -> int:  #76 (line in Coconut source)
    """
    after :: Int -> TimeUnit -> Int
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(timeToMicros)(unit, n)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after)  #76 (line in Coconut source)


def within(n: int, unit: TimeUnit) -> TimeInterval:  #83 (line in Coconut source)
    """
    within :: Int -> TimeUnit -> TimeInterval
    """  #86 (line in Coconut source)
    return TimeInterval(unit, n)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #83 (line in Coconut source)


def microSeconds(n: int) -> TimeInterval:  #90 (line in Coconut source)
    """
    microSeconds :: Int -> TimeInterval
    """  #93 (line in Coconut source)
    return TimeInterval(Micros(), n)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(microSeconds)  #90 (line in Coconut source)


def milliSeconds(n: int) -> TimeInterval:  #97 (line in Coconut source)
    """
    milliSeconds :: Int -> TimeInterval
    """  #100 (line in Coconut source)
    return TimeInterval(Millis(), n)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(milliSeconds)  #97 (line in Coconut source)


def seconds(n: int) -> TimeInterval:  #104 (line in Coconut source)
    """
    seconds :: Int -> TimeInterval
    """  #107 (line in Coconut source)
    return TimeInterval(Seconds(), n)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seconds)  #104 (line in Coconut source)


def minutes(n: int) -> TimeInterval:  #111 (line in Coconut source)
    """
    minutes :: Int -> TimeInterval
    """  #114 (line in Coconut source)
    return TimeInterval(Minutes(), n)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minutes)  #111 (line in Coconut source)


def hours(n: int) -> TimeInterval:  #118 (line in Coconut source)
    """
    hours :: Int -> TimeInterval
    """  #121 (line in Coconut source)
    return TimeInterval(Hours(), n)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hours)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def timeIntervalToDiffTime(interval: TimeInterval) -> NominalDiffTime:  #125 (line in Coconut source)
    """
    timeIntervalToDiffTime :: TimeInterval -> NominalDiffTime
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(NominalDiffTime)(asTimeout(interval) * 1000000)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeIntervalToDiffTime)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def diffTimeToTimeInterval(diff: NominalDiffTime) -> TimeInterval:  #132 (line in Coconut source)
    """
    diffTimeToTimeInterval :: NominalDiffTime -> TimeInterval
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(microSeconds)(round(diff.picoseconds / 1000000))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffTimeToTimeInterval)  #132 (line in Coconut source)


if TYPE_CHECKING:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def delayToDiffTime(delay: AnyDelay) -> NominalDiffTime:  #139 (line in Coconut source)
        """
    delayToDiffTime :: Delay -> NominalDiffTime
    """  #139 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #139 (line in Coconut source)
            if _coconut.isinstance(delay, Delay) or _coconut.isinstance(delay, NoDelay) or _coconut.isinstance(delay, Infinity):  #139 (line in Coconut source)
                pass  #139 (line in Coconut source)
            else:  #139 (line in Coconut source)
                _coconut.match_must_be_total(delay)  #139 (line in Coconut source)
        if _coconut.isinstance(delay, Delay):  #144 (line in Coconut source)
            interval = delay.interval  #144 (line in Coconut source)
            return timeIntervalToDiffTime(interval)  #144 (line in Coconut source)
        if _coconut.isinstance(delay, NoDelay):  #145 (line in Coconut source)
            return NominalDiffTime(0)  #145 (line in Coconut source)
        if _coconut.isinstance(delay, Infinity):  #146 (line in Coconut source)
            return error("delayToDiffTime: Infinity isn't a number of seconds")  #146 (line in Coconut source)


        raise _coconut.NotImplementedError  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('1 delay', {"delay": 'AnyDelay', "return": 'NominalDiffTime'})  #139 (line in Coconut source)
    def delayToDiffTime(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)
        """
    delayToDiffTime :: Delay -> NominalDiffTime
    """  #139 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
        if not _coconut_match_check_2:  #144 (line in Coconut source)
            if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Delay):  #144 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Delay and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, Delay, 'Delay', 1)  #144 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_interval = _coconut_match_temp_28[0]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_2 = True  #144 (line in Coconut source)
            if _coconut_match_check_2:  #144 (line in Coconut source)
                interval = _coconut_match_set_name_interval  #144 (line in Coconut source)

                return _coconut_tail_call_of(timeIntervalToDiffTime)(interval)  #144 (line in Coconut source)

        if not _coconut_match_check_2:  #145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, NoDelay):  #145 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is NoDelay and _coconut.len(_coconut_match_temp_29) == 0 else _coconut_match_data_fields(_coconut_match_temp_29, NoDelay, 'NoDelay', 0)  #145 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_2 = True  #145 (line in Coconut source)
            if _coconut_match_check_2:  #145 (line in Coconut source)

                return _coconut_tail_call_of(NominalDiffTime)(0)  #145 (line in Coconut source)

        if not _coconut_match_check_2:  #146 (line in Coconut source)
            if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Infinity):  #146 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is Infinity and _coconut.len(_coconut_match_temp_31) == 0 else _coconut_match_data_fields(_coconut_match_temp_31, Infinity, 'Infinity', 0)  #146 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_2 = True  #146 (line in Coconut source)
            if _coconut_match_check_2:  #146 (line in Coconut source)

                return _coconut_tail_call_of(error)("delayToDiffTime: Infinity isn't a number of seconds")  #146 (line in Coconut source)



        if _coconut_match_check_2 is False:  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def delayToDiffTime', _coconut_match_args, _coconut_match_kwargs)  #139 (line in Coconut source)




def diffTimeToDelay(diff: NominalDiffTime) -> AnyDelay:  #149 (line in Coconut source)
    """
    diffTimeToDelay :: NominalDiffTime -> Delay
    """  #152 (line in Coconut source)
    return Delay(diffTimeToTimeInterval(diff))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffTimeToDelay)  #149 (line in Coconut source)


__all__ = [  #156 (line in Coconut source)
    "Days",  #157 (line in Coconut source)
    "Hours",  #158 (line in Coconut source)
    "Minutes",  #159 (line in Coconut source)
    "Seconds",  #160 (line in Coconut source)
    "Millis",  #161 (line in Coconut source)
    "Micros",  #162 (line in Coconut source)
    "TimeUnit",  #163 (line in Coconut source)
    "TimeInterval",  #164 (line in Coconut source)
    "AnyDelay",  #165 (line in Coconut source)
    "Delay",  #166 (line in Coconut source)
    "Infinity",  #167 (line in Coconut source)
    "NoDelay",  #168 (line in Coconut source)
    "timeToMicros",  #169 (line in Coconut source)
    "asTimeout",  #170 (line in Coconut source)
    "after",  #171 (line in Coconut source)
    "within",  #172 (line in Coconut source)
    "microSeconds",  #173 (line in Coconut source)
    "milliSeconds",  #174 (line in Coconut source)
    "seconds",  #175 (line in Coconut source)
    "minutes",  #176 (line in Coconut source)
    "hours",  #177 (line in Coconut source)
    "timeIntervalToDiffTime",  #178 (line in Coconut source)
    "diffTimeToTimeInterval",  #179 (line in Coconut source)
    "delayToDiffTime",  #180 (line in Coconut source)
    "diffTimeToDelay"]  #181 (line in Coconut source)
