#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf7e04f60

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/Geo.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.Geo: places, and what's near them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Database.Redis.Commands.Strings import Condition  #9 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #10 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #10 (line in Coconut source)
from prelude.Database.Redis.Protocol import Bulk  #11 (line in Coconut source)
from prelude.Database.Redis.Protocol import Integer  #11 (line in Coconut source)
from prelude.Database.Redis.Protocol import MultiBulk  #11 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #11 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #12 (line in Coconut source)
from prelude.Database.Redis.Types import decode  #12 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #12 (line in Coconut source)
from prelude.Database.Redis.Types import option  #12 (line in Coconut source)
from prelude.Database.Redis.Types import record  #12 (line in Coconut source)


class _coconut_union_GeoUnit(_coconut.union_base):  #15 (line in Coconut source)
    """
    data GeoUnit = GeoMeters | GeoKilometers | GeoFeet | GeoMiles
    """  #18 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GeoMeters], _coconut.typing.Type[GeoKilometers], _coconut.typing.Type[GeoFeet], _coconut.typing.Type[GeoMiles]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GeoUnit]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('GeoMeters', 'GeoKilometers', 'GeoFeet', 'GeoMiles')  #15 (line in Coconut source)

    if TYPE_CHECKING:  #25 (line in Coconut source)
        def __encode__(self: GeoUnit) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #25 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #25 (line in Coconut source)
                if _coconut.isinstance(self, GeoMeters) or _coconut.isinstance(self, GeoKilometers) or _coconut.isinstance(self, GeoFeet) or _coconut.isinstance(self, GeoMiles):  #25 (line in Coconut source)
                    pass  #25 (line in Coconut source)
                else:  #25 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #25 (line in Coconut source)
            if _coconut.isinstance(self, GeoMeters):  #27 (line in Coconut source)
                return b"m"  #27 (line in Coconut source)
            if _coconut.isinstance(self, GeoKilometers):  #28 (line in Coconut source)
                return b"km"  #28 (line in Coconut source)
            if _coconut.isinstance(self, GeoFeet):  #29 (line in Coconut source)
                return b"ft"  #29 (line in Coconut source)
            if _coconut.isinstance(self, GeoMiles):  #30 (line in Coconut source)
                return b"mi"  #30 (line in Coconut source)


            raise _coconut.NotImplementedError  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #25 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #25 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #25 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #25 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #25 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #25 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #25 (line in Coconut source)
            if not _coconut_match_check_0:  #27 (line in Coconut source)
                if _coconut_match_args_len == 1:  #27 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #27 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, GeoMeters):  #27 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is GeoMeters and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, GeoMeters, 'GeoMeters', 0)  #27 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #27 (line in Coconut source)
                            if not _coconut_match_kwargs:  #27 (line in Coconut source)
                                _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)

                    return b"m"  #27 (line in Coconut source)

            if not _coconut_match_check_0:  #28 (line in Coconut source)
                if _coconut_match_args_len == 1:  #28 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #28 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, GeoKilometers):  #28 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is GeoKilometers and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, GeoKilometers, 'GeoKilometers', 0)  #28 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #28 (line in Coconut source)
                            if not _coconut_match_kwargs:  #28 (line in Coconut source)
                                _coconut_match_check_0 = True  #28 (line in Coconut source)
                if _coconut_match_check_0:  #28 (line in Coconut source)

                    return b"km"  #28 (line in Coconut source)

            if not _coconut_match_check_0:  #29 (line in Coconut source)
                if _coconut_match_args_len == 1:  #29 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #29 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, GeoFeet):  #29 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is GeoFeet and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, GeoFeet, 'GeoFeet', 0)  #29 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #29 (line in Coconut source)
                            if not _coconut_match_kwargs:  #29 (line in Coconut source)
                                _coconut_match_check_0 = True  #29 (line in Coconut source)
                if _coconut_match_check_0:  #29 (line in Coconut source)

                    return b"ft"  #29 (line in Coconut source)

            if not _coconut_match_check_0:  #30 (line in Coconut source)
                if _coconut_match_args_len == 1:  #30 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #30 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, GeoMiles):  #30 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is GeoMiles and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, GeoMiles, 'GeoMiles', 0)  #30 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #30 (line in Coconut source)
                            if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                _coconut_match_check_0 = True  #30 (line in Coconut source)
                if _coconut_match_check_0:  #30 (line in Coconut source)

                    return b"mi"  #30 (line in Coconut source)



            if _coconut_match_check_0 is False:  #25 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #25 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #15 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GeoUnit = _coconut.class_named(_coconut_py_str('GeoUnit'))(_coconut_union_GeoUnit)  #15 (line in Coconut source)
class GeoMeters(_coconut_union_GeoUnit, _coconut.collections.namedtuple("GeoMeters", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

class GeoKilometers(_coconut_union_GeoUnit, _coconut.collections.namedtuple("GeoKilometers", ()), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ()  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

class GeoFeet(_coconut_union_GeoUnit, _coconut.collections.namedtuple("GeoFeet", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

class GeoMiles(_coconut_union_GeoUnit, _coconut.collections.namedtuple("GeoMiles", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    GeoUnit: _coconut.typing.TypeAlias = GeoMeters | GeoKilometers | GeoFeet | GeoMiles  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_GeoUnit.__union_variants__ = (GeoMeters, GeoKilometers, GeoFeet, GeoMiles)  #15 (line in Coconut source)
    _coconut_union_GeoUnit.__union__ = _coconut_union_GeoUnit  #15 (line in Coconut source)
    GeoUnit = _coconut_union_GeoUnit  #15 (line in Coconut source)

class _coconut_union_GeoOrder(_coconut.union_base):  #33 (line in Coconut source)
    """
    data GeoOrder = GeoAsc | GeoDesc
    """  #36 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GeoAsc], _coconut.typing.Type[GeoDesc]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GeoOrder]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('GeoAsc', 'GeoDesc')  #33 (line in Coconut source)

    if TYPE_CHECKING:  #41 (line in Coconut source)
        def __encode__(self: GeoOrder) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #41 (line in Coconut source)
                if _coconut.isinstance(self, GeoAsc) or _coconut.isinstance(self, GeoDesc):  #41 (line in Coconut source)
                    pass  #41 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #41 (line in Coconut source)
            if _coconut.isinstance(self, GeoAsc):  #43 (line in Coconut source)
                return b"ASC"  #43 (line in Coconut source)
            if _coconut.isinstance(self, GeoDesc):  #44 (line in Coconut source)
                return b"DESC"  #44 (line in Coconut source)


            raise _coconut.NotImplementedError  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #41 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #41 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #41 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #41 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
            if not _coconut_match_check_1:  #43 (line in Coconut source)
                if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, GeoAsc):  #43 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is GeoAsc and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, GeoAsc, 'GeoAsc', 0)  #43 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_1 = True  #43 (line in Coconut source)
                if _coconut_match_check_1:  #43 (line in Coconut source)

                    return b"ASC"  #43 (line in Coconut source)

            if not _coconut_match_check_1:  #44 (line in Coconut source)
                if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, GeoDesc):  #44 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is GeoDesc and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, GeoDesc, 'GeoDesc', 0)  #44 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_1 = True  #44 (line in Coconut source)
                if _coconut_match_check_1:  #44 (line in Coconut source)

                    return b"DESC"  #44 (line in Coconut source)



            if _coconut_match_check_1 is False:  #41 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #33 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GeoOrder = _coconut.class_named(_coconut_py_str('GeoOrder'))(_coconut_union_GeoOrder)  #33 (line in Coconut source)
class GeoAsc(_coconut_union_GeoOrder, _coconut.collections.namedtuple("GeoAsc", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

class GeoDesc(_coconut_union_GeoOrder, _coconut.collections.namedtuple("GeoDesc", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    GeoOrder: _coconut.typing.TypeAlias = GeoAsc | GeoDesc  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_GeoOrder.__union_variants__ = (GeoAsc, GeoDesc)  #33 (line in Coconut source)
    _coconut_union_GeoOrder.__union__ = _coconut_union_GeoOrder  #33 (line in Coconut source)
    GeoOrder = _coconut_union_GeoOrder  #33 (line in Coconut source)

class GeoCoordinates(_coconut.NamedTuple("GeoCoordinates", [("geoLongitude", 'float'), ("geoLatitude", 'float')])):  #47 (line in Coconut source)
    """
    data GeoCoordinates = GeoCoordinates {..}
    """  #50 (line in Coconut source)


    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('geoLongitude', 'geoLatitude')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        geoLongitude: float  #47 (line in Coconut source)
        geoLatitude: float  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (geoLongitude, geoLatitude,) = _coconut.data_field_getters(2)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('geoLongitude', 'geoLatitude'))  #47 (line in Coconut source)

class GeoLocation(_coconut.NamedTuple("GeoLocation", [("geoLocationMember", 'bytes'), ("geoLocationDist", 'Maybe[float]'), ("geoLocationHash", 'Maybe[int]'), ("geoLocationCoordinates", 'Maybe[GeoCoordinates]')])):  #53 (line in Coconut source)
    """
    data GeoLocation = GeoLocation {..}
    """  #61 (line in Coconut source)

    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('geoLocationMember', 'geoLocationDist', 'geoLocationHash', 'geoLocationCoordinates')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        geoLocationMember: bytes  #53 (line in Coconut source)
        geoLocationDist: Maybe[float]  #53 (line in Coconut source)
        geoLocationHash: Maybe[int]  #53 (line in Coconut source)
        geoLocationCoordinates: Maybe[GeoCoordinates]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (geoLocationMember, geoLocationDist, geoLocationHash, geoLocationCoordinates,) = _coconut.data_field_getters(4)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

    @staticmethod  #63 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, GeoLocation]:  #64 (line in Coconut source)
        _coconut_case_match_to_0 = r  #65 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_match_set_name_member = _coconut.unmatched  #66 (line in Coconut source)
            _coconut_match_set_name_details = _coconut.unmatched  #66 (line in Coconut source)
            member = _coconut.unmatched  #66 (line in Coconut source)
            details = _coconut.unmatched  #66 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, MultiBulk if TYPE_CHECKING or _coconut_type(MultiBulk) is _coconut_type else _coconut_checkable(MultiBulk)):  #66 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #66 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_temp_12[0]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #66 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #66 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14[0]  #66 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_15) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0)):  #66 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut.list(_coconut_match_temp_15) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_15) is not _coconut.list else _coconut_match_temp_15  #66 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_16) >= 1:  #66 (line in Coconut source)
                                _coconut_match_set_name_member = _coconut_match_temp_16[0]  #66 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_temp_16[1:]  #66 (line in Coconut source)
                                _coconut_match_set_name_details = _coconut_match_temp_17  #66 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #66 (line in Coconut source)
        if _coconut_case_match_check_0:  #66 (line in Coconut source)
            member = _coconut_match_set_name_member  #66 (line in Coconut source)
            details = _coconut_match_set_name_details  #66 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types))):  #66 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case MultiBulk(Just([member, *details]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #66 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
            # (each detail is only there if it was asked for)
            kinds = {type(detail): detail for detail in details}  #68 (line in Coconut source)
            return _coconut_tail_call_of(record)(  #69 (line in Coconut source)
                GeoLocation,  #70 (line in Coconut source)
                ["member", "distance", "hash", "coordinates"], {  #71 (line in Coconut source)
                    b"member": member,  #73 (line in Coconut source)
                    b"distance": kinds.get(Bulk, Bulk(nothing)),  #74 (line in Coconut source)
                    b"hash": kinds.get(Integer, Bulk(nothing)),  #75 (line in Coconut source)
                    b"coordinates": kinds.get(MultiBulk, Bulk(nothing))})  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #79 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(  #80 (line in Coconut source)
                lambda name: GeoLocation(name, nothing, nothing, nothing),  #81 (line in Coconut source)
                decode(bytes, r))  #80 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('geoLocationMember', 'geoLocationDist', 'geoLocationHash', 'geoLocationCoordinates'))  #80 (line in Coconut source)

class _coconut_union_GeoSearchFrom(_coconut.union_base):  #85 (line in Coconut source)
    """
    data GeoSearchFrom = GeoSearchFromMember ByteString | GeoSearchFromLonLat
        Double Double
    """  #89 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GeoSearchFromMember], _coconut.typing.Type[GeoSearchFromLonLat]], ...]]'  #85 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GeoSearchFrom]]'  #85 (line in Coconut source)
    else:  #85 (line in Coconut source)
        _coconut_union_variants = ('GeoSearchFromMember', 'GeoSearchFromLonLat')  #85 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GeoSearchFrom = _coconut.class_named(_coconut_py_str('GeoSearchFrom'))(_coconut_union_GeoSearchFrom)  #85 (line in Coconut source)
class GeoSearchFromMember(_coconut_union_GeoSearchFrom, _coconut.NamedTuple("GeoSearchFromMember", [("member", 'ByteString')]), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('member',)  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        member: ByteString  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (member,) = _coconut.data_field_getters(1)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('member',))  #90 (line in Coconut source)
class GeoSearchFromLonLat(_coconut_union_GeoSearchFrom, _coconut.NamedTuple("GeoSearchFromLonLat", [("longitude", 'float'), ("latitude", 'float')]), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('longitude', 'latitude')  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        longitude: float  #91 (line in Coconut source)
        latitude: float  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (longitude, latitude,) = _coconut.data_field_getters(2)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('longitude', 'latitude'))  #91 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    GeoSearchFrom: _coconut.typing.TypeAlias = GeoSearchFromMember | GeoSearchFromLonLat  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    _coconut_union_GeoSearchFrom.__union_variants__ = (GeoSearchFromMember, GeoSearchFromLonLat)  #85 (line in Coconut source)
    _coconut_union_GeoSearchFrom.__union__ = _coconut_union_GeoSearchFrom  #85 (line in Coconut source)
    GeoSearchFrom = _coconut_union_GeoSearchFrom  #85 (line in Coconut source)

class _coconut_union_GeoSearchBy(_coconut.union_base):  #94 (line in Coconut source)
    """
    data GeoSearchBy = GeoSearchByRadius Double GeoUnit | GeoSearchByBox Double
        Double GeoUnit
    """  #98 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    if TYPE_CHECKING:  #94 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GeoSearchByRadius], _coconut.typing.Type[GeoSearchByBox]], ...]]'  #94 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GeoSearchBy]]'  #94 (line in Coconut source)
    else:  #94 (line in Coconut source)
        _coconut_union_variants = ('GeoSearchByRadius', 'GeoSearchByBox')  #94 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GeoSearchBy = _coconut.class_named(_coconut_py_str('GeoSearchBy'))(_coconut_union_GeoSearchBy)  #94 (line in Coconut source)
class GeoSearchByRadius(_coconut_union_GeoSearchBy, _coconut.NamedTuple("GeoSearchByRadius", [("radius", 'float'), ("unit", 'GeoUnit')]), _coconut.union_variant):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('radius', 'unit')  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        radius: float  #99 (line in Coconut source)
        unit: GeoUnit  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius, unit,) = _coconut.data_field_getters(2)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius', 'unit'))  #99 (line in Coconut source)
class GeoSearchByBox(_coconut_union_GeoSearchBy, _coconut.NamedTuple("GeoSearchByBox", [("width", 'float'), ("height", 'float'), ("unit", 'GeoUnit')]), _coconut.union_variant):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('width', 'height', 'unit')  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        width: float  #100 (line in Coconut source)
        height: float  #100 (line in Coconut source)
        unit: GeoUnit  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, height, unit,) = _coconut.data_field_getters(3)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'height', 'unit'))  #100 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    GeoSearchBy: _coconut.typing.TypeAlias = GeoSearchByRadius | GeoSearchByBox  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    _coconut_union_GeoSearchBy.__union_variants__ = (GeoSearchByRadius, GeoSearchByBox)  #94 (line in Coconut source)
    _coconut_union_GeoSearchBy.__union__ = _coconut_union_GeoSearchBy  #94 (line in Coconut source)
    GeoSearchBy = _coconut_union_GeoSearchBy  #94 (line in Coconut source)

class GeoSearchOpts(_coconut.NamedTuple("GeoSearchOpts", [("geoSearchWithCoord", 'bool'), ("geoSearchWithDist", 'bool'), ("geoSearchWithHash", 'bool'), ("geoSearchCount", 'Maybe[int]'), ("geoSearchCountAny", 'bool'), ("geoSearchOrder", 'Maybe[GeoOrder]')])):  #103 (line in Coconut source)
    """
    data GeoSearchOpts = GeoSearchOpts {..}
    """  #113 (line in Coconut source)


    #: defaultGeoSearchOpts :: GeoSearchOpts
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('geoSearchWithCoord', 'geoSearchWithDist', 'geoSearchWithHash', 'geoSearchCount', 'geoSearchCountAny', 'geoSearchOrder')  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        geoSearchWithCoord: bool  #103 (line in Coconut source)
        geoSearchWithDist: bool  #103 (line in Coconut source)
        geoSearchWithHash: bool  #103 (line in Coconut source)
        geoSearchCount: Maybe[int]  #103 (line in Coconut source)
        geoSearchCountAny: bool  #103 (line in Coconut source)
        geoSearchOrder: Maybe[GeoOrder]  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (geoSearchWithCoord, geoSearchWithDist, geoSearchWithHash, geoSearchCount, geoSearchCountAny, geoSearchOrder,) = _coconut.data_field_getters(6)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    def __new__(cls,  #103 (line in Coconut source)
        geoSearchWithCoord: bool=False,  #104 (line in Coconut source)
        geoSearchWithDist: bool=False,  #105 (line in Coconut source)
        geoSearchWithHash: bool=False,  #106 (line in Coconut source)
        geoSearchCount: Maybe[int]=nothing,  #107 (line in Coconut source)
        geoSearchCountAny: bool=False,  #108 (line in Coconut source)
        geoSearchOrder: Maybe[GeoOrder]=nothing):  #109 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (geoSearchWithCoord, geoSearchWithDist, geoSearchWithHash, geoSearchCount, geoSearchCountAny, geoSearchOrder))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #103 (line in Coconut source)
        _field_defaults = {"geoSearchWithCoord": __new__.__defaults__[0], "geoSearchWithDist": __new__.__defaults__[1], "geoSearchWithHash": __new__.__defaults__[2], "geoSearchCount": __new__.__defaults__[3], "geoSearchCountAny": __new__.__defaults__[4], "geoSearchOrder": __new__.__defaults__[5]}  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('geoSearchWithCoord', 'geoSearchWithDist', 'geoSearchWithHash', 'geoSearchCount', 'geoSearchCountAny', 'geoSearchOrder'))  #103 (line in Coconut source)

defaultGeoSearchOpts: GeoSearchOpts = GeoSearchOpts()  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


class GeoSearchStoreOpts(_coconut.NamedTuple("GeoSearchStoreOpts", [("geoSearchStoreCount", 'Maybe[int]'), ("geoSearchStoreCountAny", 'bool'), ("geoSearchStoreOrder", 'Maybe[GeoOrder]'), ("geoSearchStoreStoredist", 'bool')])):  #120 (line in Coconut source)
    """
    data GeoSearchStoreOpts = GeoSearchStoreOpts {..}
    """  #128 (line in Coconut source)


    #: defaultGeoSearchStoreOpts :: GeoSearchStoreOpts
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('geoSearchStoreCount', 'geoSearchStoreCountAny', 'geoSearchStoreOrder', 'geoSearchStoreStoredist')  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        geoSearchStoreCount: Maybe[int]  #120 (line in Coconut source)
        geoSearchStoreCountAny: bool  #120 (line in Coconut source)
        geoSearchStoreOrder: Maybe[GeoOrder]  #120 (line in Coconut source)
        geoSearchStoreStoredist: bool  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (geoSearchStoreCount, geoSearchStoreCountAny, geoSearchStoreOrder, geoSearchStoreStoredist,) = _coconut.data_field_getters(4)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    def __new__(cls,  #120 (line in Coconut source)
        geoSearchStoreCount: Maybe[int]=nothing,  #121 (line in Coconut source)
        geoSearchStoreCountAny: bool=False,  #122 (line in Coconut source)
        geoSearchStoreOrder: Maybe[GeoOrder]=nothing,  #123 (line in Coconut source)
        geoSearchStoreStoredist: bool=False):  #124 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (geoSearchStoreCount, geoSearchStoreCountAny, geoSearchStoreOrder, geoSearchStoreStoredist))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #120 (line in Coconut source)
        _field_defaults = {"geoSearchStoreCount": __new__.__defaults__[0], "geoSearchStoreCountAny": __new__.__defaults__[1], "geoSearchStoreOrder": __new__.__defaults__[2], "geoSearchStoreStoredist": __new__.__defaults__[3]}  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('geoSearchStoreCount', 'geoSearchStoreCountAny', 'geoSearchStoreOrder', 'geoSearchStoreStoredist'))  #120 (line in Coconut source)

defaultGeoSearchStoreOpts: GeoSearchStoreOpts = GeoSearchStoreOpts()  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)


class GeoAddOpts(_coconut.NamedTuple("GeoAddOpts", [("geoAddCondition", 'Maybe[Condition]'), ("geoAddChange", 'bool')])):  #135 (line in Coconut source)
    """
    data GeoAddOpts = GeoAddOpts {..}
    -- adds one or more members to a geospatial index
    """  #139 (line in Coconut source)


    #: defaultGeoAddOpts :: GeoAddOpts
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('geoAddCondition', 'geoAddChange')  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        geoAddCondition: Maybe[Condition]  #135 (line in Coconut source)
        geoAddChange: bool  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (geoAddCondition, geoAddChange,) = _coconut.data_field_getters(2)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    def __new__(cls, geoAddCondition: Maybe[Condition]=nothing, geoAddChange: bool=False):  #135 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (geoAddCondition, geoAddChange))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #135 (line in Coconut source)
        _field_defaults = {"geoAddCondition": __new__.__defaults__[0], "geoAddChange": __new__.__defaults__[1]}  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('geoAddCondition', 'geoAddChange'))  #135 (line in Coconut source)

defaultGeoAddOpts: GeoAddOpts = GeoAddOpts()  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def geoadd(key: ByteString, values: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, ByteString])]) -> Returning[int]:  #146 (line in Coconut source)
    """
    geoadd :: RedisCtx m f => ByteString -> [(Double, Double, ByteString)] -> m (f Integer)
    -- adds one or more members to a geospatial index
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(geoaddOpts)(key, values, defaultGeoAddOpts)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geoadd)  #146 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def geoaddOpts(  #154 (line in Coconut source)
    key: ByteString,  #155 (line in Coconut source)
    values: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float, ByteString])],  #156 (line in Coconut source)
    opts: GeoAddOpts  #157 (line in Coconut source)
    ) -> Returning[int]:  #158 (line in Coconut source)
    """
    geoaddOpts :: RedisCtx m f => ByteString -> [(Double, Double, ByteString)] -> GeoAddOpts -> m (f Integer)
    -- adds one or more members to a geospatial index
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #163 (line in Coconut source)
        int, [  #164 (line in Coconut source)
            "GEOADD",  #166 (line in Coconut source)
            key,  #167 (line in Coconut source)
            *option(opts.geoAddCondition),  #168 (line in Coconut source)
            *flag(opts.geoAddChange, "CH"),  #169 (line in Coconut source)
            *flatten(values)])  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geoaddOpts)  #154 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def geodist(  #175 (line in Coconut source)
    key: ByteString,  #176 (line in Coconut source)
    member1: ByteString,  #177 (line in Coconut source)
    member2: ByteString,  #178 (line in Coconut source)
    munit: Maybe[GeoUnit]  #179 (line in Coconut source)
    ) -> Returning[Maybe[float]]:  #180 (line in Coconut source)
    """
    geodist :: RedisCtx m f => ByteString -> ByteString -> ByteString -> Maybe GeoUnit -> m (f (Maybe Double))
    -- returns the distance between two members of a geospatial index
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[float], ["GEODIST", key, member1, member2, *option(munit)])  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geodist)  #175 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def geopos(  #188 (line in Coconut source)
    key: ByteString,  #189 (line in Coconut source)
    members: _coconut.typing.Sequence[ByteString]  #190 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[Maybe[GeoCoordinates]]]:  #191 (line in Coconut source)
    """
    geopos :: RedisCtx m f => ByteString -> [ByteString] -> m (f [Maybe GeoCoordinates])
    -- returns the longitude and latitude of members from a geospatial index
    """  #195 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[GeoCoordinates]]  #196 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Maybe[GeoCoordinates]]', _coconut_type_expr_0], ["GEOPOS", key, *members])  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geopos)  #188 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    def _geoSearchFromArgs(x: GeoSearchFrom) -> T.List[T.Any]:  #199 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #199 (line in Coconut source)
            if _coconut.isinstance(x, GeoSearchFromMember) or _coconut.isinstance(x, GeoSearchFromLonLat):  #199 (line in Coconut source)
                pass  #199 (line in Coconut source)
            else:  #199 (line in Coconut source)
                _coconut.match_must_be_total(x)  #199 (line in Coconut source)
        if _coconut.isinstance(x, GeoSearchFromMember):  #201 (line in Coconut source)
            member = x.member  #201 (line in Coconut source)
            return ["FROMMEMBER", member]  #201 (line in Coconut source)
        if _coconut.isinstance(x, GeoSearchFromLonLat):  #202 (line in Coconut source)
            lon = x.longitude  #202 (line in Coconut source)
            lat = x.latitude  #202 (line in Coconut source)
            return ["FROMLONLAT", lon, lat]  #202 (line in Coconut source)


        raise _coconut.NotImplementedError  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'GeoSearchFrom', "return": 'T.List[T.Any]'})  #199 (line in Coconut source)
    def _geoSearchFromArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        if not _coconut_match_check_2:  #201 (line in Coconut source)
            if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, GeoSearchFromMember):  #201 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is GeoSearchFromMember and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, GeoSearchFromMember, 'GeoSearchFromMember', 1)  #201 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #201 (line in Coconut source)
                        _coconut_match_set_name_member = _coconut_match_temp_19[0]  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_2 = True  #201 (line in Coconut source)
            if _coconut_match_check_2:  #201 (line in Coconut source)
                member = _coconut_match_set_name_member  #201 (line in Coconut source)

                return ["FROMMEMBER", member]  #201 (line in Coconut source)

        if not _coconut_match_check_2:  #202 (line in Coconut source)
            if _coconut_match_args_len == 1:  #202 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, GeoSearchFromLonLat):  #202 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is GeoSearchFromLonLat and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, GeoSearchFromLonLat, 'GeoSearchFromLonLat', 2)  #202 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #202 (line in Coconut source)
                        _coconut_match_set_name_lon = _coconut_match_temp_21[0]  #202 (line in Coconut source)
                        _coconut_match_set_name_lat = _coconut_match_temp_21[1]  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_2 = True  #202 (line in Coconut source)
            if _coconut_match_check_2:  #202 (line in Coconut source)
                lon = _coconut_match_set_name_lon  #202 (line in Coconut source)
                lat = _coconut_match_set_name_lat  #202 (line in Coconut source)

                return ["FROMLONLAT", lon, lat]  #202 (line in Coconut source)



        if _coconut_match_check_2 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _geoSearchFromArgs', _coconut_match_args, _coconut_match_kwargs)  #199 (line in Coconut source)




if TYPE_CHECKING:  #205 (line in Coconut source)
    def _geoSearchByArgs(x: GeoSearchBy) -> T.List[T.Any]:  #205 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #205 (line in Coconut source)
            if _coconut.isinstance(x, GeoSearchByRadius) or _coconut.isinstance(x, GeoSearchByBox):  #205 (line in Coconut source)
                pass  #205 (line in Coconut source)
            else:  #205 (line in Coconut source)
                _coconut.match_must_be_total(x)  #205 (line in Coconut source)
        if _coconut.isinstance(x, GeoSearchByRadius):  #207 (line in Coconut source)
            radius = x.radius  #207 (line in Coconut source)
            _coconut_case_unit_0 = x.unit  #207 (line in Coconut source)
            return ["BYRADIUS", radius, _coconut_case_unit_0]  #207 (line in Coconut source)
        if _coconut.isinstance(x, GeoSearchByBox):  #208 (line in Coconut source)
            width = x.width  #208 (line in Coconut source)
            height = x.height  #208 (line in Coconut source)
            _coconut_case_unit_1 = x.unit  #208 (line in Coconut source)
            return ["BYBOX", width, height, _coconut_case_unit_1]  #208 (line in Coconut source)


        raise _coconut.NotImplementedError  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'GeoSearchBy', "return": 'T.List[T.Any]'})  #205 (line in Coconut source)
    def _geoSearchByArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
        if not _coconut_match_check_3:  #207 (line in Coconut source)
            if _coconut_match_args_len == 1:  #207 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #207 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, GeoSearchByRadius):  #207 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is GeoSearchByRadius and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, GeoSearchByRadius, 'GeoSearchByRadius', 2)  #207 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #207 (line in Coconut source)
                        _coconut_match_set_name_radius = _coconut_match_temp_23[0]  #207 (line in Coconut source)
                        _coconut_match_set_name_unit = _coconut_match_temp_23[1]  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_3 = True  #207 (line in Coconut source)
            if _coconut_match_check_3:  #207 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #207 (line in Coconut source)
                unit = _coconut_match_set_name_unit  #207 (line in Coconut source)

                return ["BYRADIUS", radius, unit]  #207 (line in Coconut source)

        if not _coconut_match_check_3:  #208 (line in Coconut source)
            if _coconut_match_args_len == 1:  #208 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, GeoSearchByBox):  #208 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is GeoSearchByBox and _coconut.len(_coconut_match_temp_24) == 3 else _coconut_match_data_fields(_coconut_match_temp_24, GeoSearchByBox, 'GeoSearchByBox', 3)  #208 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #208 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_25[0]  #208 (line in Coconut source)
                        _coconut_match_set_name_height = _coconut_match_temp_25[1]  #208 (line in Coconut source)
                        _coconut_match_set_name_unit = _coconut_match_temp_25[2]  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_3 = True  #208 (line in Coconut source)
            if _coconut_match_check_3:  #208 (line in Coconut source)
                width = _coconut_match_set_name_width  #208 (line in Coconut source)
                height = _coconut_match_set_name_height  #208 (line in Coconut source)
                unit = _coconut_match_set_name_unit  #208 (line in Coconut source)

                return ["BYBOX", width, height, unit]  #208 (line in Coconut source)



        if _coconut_match_check_3 is False:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _geoSearchByArgs', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)




def _geoSearchOptsArgs(opts: GeoSearchOpts) -> T.List[T.Any]:  #211 (line in Coconut source)
    return [  #212 (line in Coconut source)
        *option(opts.geoSearchOrder),  #213 (line in Coconut source)
        *maybe([],  #214 (line in Coconut source)
            lambda most: ["COUNT", most, *flag(opts.geoSearchCountAny, "ANY")],  #216 (line in Coconut source)
            opts.geoSearchCount),  #217 (line in Coconut source)
        *flag(opts.geoSearchWithCoord, "WITHCOORD"),  #219 (line in Coconut source)
        *flag(opts.geoSearchWithDist, "WITHDIST"),  #220 (line in Coconut source)
        *flag(opts.geoSearchWithHash, "WITHHASH")]  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_geoSearchOptsArgs)  #211 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def geoSearch(  #225 (line in Coconut source)
    key: ByteString,  #226 (line in Coconut source)
    from_: GeoSearchFrom,  #227 (line in Coconut source)
    by: GeoSearchBy,  #228 (line in Coconut source)
    opts: GeoSearchOpts  #229 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[GeoLocation]]:  #230 (line in Coconut source)
    """
    geoSearch :: RedisCtx m f => ByteString -> GeoSearchFrom -> GeoSearchBy -> GeoSearchOpts -> m
        (f [GeoLocation])
    -- queries a geospatial index for members inside an area of a box or a circle
    """  #235 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[GeoLocation]  #236 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[GeoLocation]', _coconut_type_expr_1], [  #236 (line in Coconut source)
            "GEOSEARCH",  #239 (line in Coconut source)
            key,  #240 (line in Coconut source)
            *_geoSearchFromArgs(from_),  #241 (line in Coconut source)
            *_geoSearchByArgs(by),  #242 (line in Coconut source)
            *_geoSearchOptsArgs(opts)])  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geoSearch)  #225 (line in Coconut source)


def _geoSearchStoreOptsArgs(opts: GeoSearchStoreOpts) -> T.List[T.Any]:  #248 (line in Coconut source)
    return [  #249 (line in Coconut source)
        *option(opts.geoSearchStoreOrder),  #250 (line in Coconut source)
        *maybe([],  #251 (line in Coconut source)
            lambda most: ["COUNT", most, *flag(opts.geoSearchStoreCountAny, "ANY")],  #253 (line in Coconut source)
            opts.geoSearchStoreCount),  #254 (line in Coconut source)
        *flag(opts.geoSearchStoreStoredist, "STOREDIST")]  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_geoSearchStoreOptsArgs)  #248 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def geoSearchStore(  #260 (line in Coconut source)
    destination: ByteString,  #261 (line in Coconut source)
    source: ByteString,  #262 (line in Coconut source)
    from_: GeoSearchFrom,  #263 (line in Coconut source)
    by: GeoSearchBy,  #264 (line in Coconut source)
    opts: GeoSearchStoreOpts  #265 (line in Coconut source)
    ) -> Returning[int]:  #266 (line in Coconut source)
    """
    geoSearchStore :: RedisCtx m f => ByteString -> ByteString -> GeoSearchFrom -> GeoSearchBy ->
        GeoSearchStoreOpts -> m (f Integer)
    -- queries a geospatial index for members inside an area of a box or a circle,
    --  optionally stores the result
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #273 (line in Coconut source)
        int, [  #274 (line in Coconut source)
            "GEOSEARCHSTORE",  #276 (line in Coconut source)
            destination,  #277 (line in Coconut source)
            source,  #278 (line in Coconut source)
            *_geoSearchFromArgs(from_),  #279 (line in Coconut source)
            *_geoSearchByArgs(by),  #280 (line in Coconut source)
            *_geoSearchStoreOptsArgs(opts)])  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geoSearchStore)  #260 (line in Coconut source)


__all__ = [  #286 (line in Coconut source)
    "GeoUnit",  #287 (line in Coconut source)
    "GeoMeters",  #288 (line in Coconut source)
    "GeoKilometers",  #289 (line in Coconut source)
    "GeoFeet",  #290 (line in Coconut source)
    "GeoMiles",  #291 (line in Coconut source)
    "GeoOrder",  #292 (line in Coconut source)
    "GeoAsc",  #293 (line in Coconut source)
    "GeoDesc",  #294 (line in Coconut source)
    "GeoCoordinates",  #295 (line in Coconut source)
    "GeoLocation",  #296 (line in Coconut source)
    "GeoSearchFrom",  #297 (line in Coconut source)
    "GeoSearchFromMember",  #298 (line in Coconut source)
    "GeoSearchFromLonLat",  #299 (line in Coconut source)
    "GeoSearchBy",  #300 (line in Coconut source)
    "GeoSearchByRadius",  #301 (line in Coconut source)
    "GeoSearchByBox",  #302 (line in Coconut source)
    "GeoSearchOpts",  #303 (line in Coconut source)
    "defaultGeoSearchOpts",  #304 (line in Coconut source)
    "GeoSearchStoreOpts",  #305 (line in Coconut source)
    "defaultGeoSearchStoreOpts",  #306 (line in Coconut source)
    "GeoAddOpts",  #307 (line in Coconut source)
    "defaultGeoAddOpts",  #308 (line in Coconut source)
    "geoadd",  #309 (line in Coconut source)
    "geoaddOpts",  #310 (line in Coconut source)
    "geodist",  #311 (line in Coconut source)
    "geopos",  #312 (line in Coconut source)
    "geoSearch",  #313 (line in Coconut source)
    "geoSearchStore"]  #314 (line in Coconut source)
