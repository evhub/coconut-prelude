#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe57110de

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/Simple/Range.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.Range: the range types: int4range, int8range,
numrange, tsrange, tstzrange, daterange, and any others.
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #10 (line in Coconut source)
from prelude.base.deriving import Read  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.classes import liftA2  #11 (line in Coconut source)
from prelude.base.ok import Ok  #12 (line in Coconut source)
from prelude.base.types import GT  #13 (line in Coconut source)
from prelude.base.types import LT  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Ordering  #13 (line in Coconut source)
from prelude.base.types import compare  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Arrays import esc  #14 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import ConversionFailed  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import FieldParser  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import Incompatible  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import UnexpectedNull  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import fromField  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import returnError  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import typeInfo  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Action  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Conversion  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Escape  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Field  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Plain  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.ToField import toField  #27 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo import Range  #28 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo import TypeInfo  #28 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #42 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_RangeBound: 'RangeBound[_coconut.typing.Any]'  #32 (line in Coconut source)
@deriving(Read)  #31 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('RangeBound'))  #32 (line in Coconut source)
class _coconut_union_RangeBound(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
    """
    data RangeBound a = NegInfinity | Inclusive a | Exclusive a | PosInfinity
    """  #35 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_RangeBound[_coconut.typing.Any]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RangeBound[_coconut.typing.Any]]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('NegInfinity', 'Inclusive', 'Exclusive', 'PosInfinity')  #32 (line in Coconut source)

    if TYPE_CHECKING:  #42 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[NegInfinity[_coconut_typevar_A_0], Inclusive[_coconut_typevar_A_0], Exclusive[_coconut_typevar_A_0], PosInfinity[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> RangeBound[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #42 (line in Coconut source)
                if _coconut.isinstance(self, Inclusive) or _coconut.isinstance(self, Exclusive) or _coconut.isinstance(self, NegInfinity) or _coconut.isinstance(self, PosInfinity):  #42 (line in Coconut source)
                    pass  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #42 (line in Coconut source)
            if _coconut.isinstance(self, Inclusive):  #44 (line in Coconut source)
                _coconut_case_x_0 = self.x  #44 (line in Coconut source)
                return Inclusive(func(_coconut_case_x_0))  #44 (line in Coconut source)
            if _coconut.isinstance(self, Exclusive):  #45 (line in Coconut source)
                _coconut_case_x_1 = self.x  #45 (line in Coconut source)
                return Exclusive(func(_coconut_case_x_1))  #45 (line in Coconut source)
            if _coconut.isinstance(self, NegInfinity):  #46 (line in Coconut source)
                return NegInfinity()  #46 (line in Coconut source)
            if _coconut.isinstance(self, PosInfinity):  #47 (line in Coconut source)
                return PosInfinity()  #47 (line in Coconut source)


            raise _coconut.NotImplementedError  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #42 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #42 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #42 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #42 (line in Coconut source)
            if not _coconut_match_check_0:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #44 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Inclusive):  #44 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Inclusive, 'Inclusive', 1)  #44 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #44 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #44 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    x = _coconut_match_set_name_x  #44 (line in Coconut source)
                    func = _coconut_match_set_name_func  #44 (line in Coconut source)

                    return Inclusive(func(x))  #44 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #45 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #45 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Exclusive):  #45 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, Exclusive, 'Exclusive', 1)  #45 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #45 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #45 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    x = _coconut_match_set_name_x  #45 (line in Coconut source)
                    func = _coconut_match_set_name_func  #45 (line in Coconut source)

                    return Exclusive(func(x))  #45 (line in Coconut source)

            if not _coconut_match_check_0:  #46 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #46 (line in Coconut source)
                if _coconut_match_args_len == 2:  #46 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #46 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, NegInfinity):  #46 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, NegInfinity, 'NegInfinity', 0)  #46 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)

                    return NegInfinity()  #46 (line in Coconut source)

            if not _coconut_match_check_0:  #47 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
                if _coconut_match_args_len == 2:  #47 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #47 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, PosInfinity):  #47 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, PosInfinity, 'PosInfinity', 0)  #47 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_0 = True  #47 (line in Coconut source)
                if _coconut_match_check_0:  #47 (line in Coconut source)

                    return PosInfinity()  #47 (line in Coconut source)



            if _coconut_match_check_0 is False:  #42 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #32 (line in Coconut source)
class NegInfinity(_coconut_union_RangeBound[_coconut_typevar_A_0], _coconut.collections.namedtuple("NegInfinity", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_Inclusive(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __match_args__ = ('x',)  #37 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #37 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_Inclusive(_coconut.NamedTuple("Inclusive", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class Inclusive(_coconut_union_RangeBound[_coconut_typevar_A_0], _coconut_data_fields_Inclusive[_coconut_typevar_A_0], _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('x',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        x: _coconut_typevar_A_0  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #37 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_fields_Exclusive(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        __match_args__ = ('x',)  #38 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #38 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    class _coconut_data_fields_Exclusive(_coconut.NamedTuple("Exclusive", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        __slots__ = ()  #38 (line in Coconut source)
class Exclusive(_coconut_union_RangeBound[_coconut_typevar_A_0], _coconut_data_fields_Exclusive[_coconut_typevar_A_0], _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('x',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        x: _coconut_typevar_A_0  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #38 (line in Coconut source)
class PosInfinity(_coconut_union_RangeBound[_coconut_typevar_A_0], _coconut.collections.namedtuple("PosInfinity", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    RangeBound: _coconut.typing.TypeAlias = _coconut.typing.Union[NegInfinity[_coconut_typevar_A_0], Inclusive[_coconut_typevar_A_0], Exclusive[_coconut_typevar_A_0], PosInfinity[_coconut_typevar_A_0]]  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_RangeBound.__union_variants__ = (NegInfinity, Inclusive, Exclusive, PosInfinity)  #32 (line in Coconut source)
    _coconut_union_RangeBound.__union__ = _coconut_union_RangeBound  #32 (line in Coconut source)
    RangeBound = _coconut_union_RangeBound  #32 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #67 (line in Coconut source)
if TYPE_CHECKING:  #51 (line in Coconut source)
    class _coconut_data_fields_PGRange(_coconut.typing.Tuple['RangeBound[_coconut_typevar_A_1]', 'RangeBound[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #51 (line in Coconut source)
        __match_args__ = ('lower', 'upper')  #51 (line in Coconut source)
        def __new__(cls, lower: 'RangeBound[_coconut_typevar_A_1]', upper: 'RangeBound[_coconut_typevar_A_1]'):  #51 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def lower(self) -> 'RangeBound[_coconut_typevar_A_1]':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def upper(self) -> 'RangeBound[_coconut_typevar_A_1]':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    class _coconut_data_fields_PGRange(_coconut.NamedTuple("PGRange", [("lower", 'RangeBound[_coconut_typevar_A_1]'), ("upper", 'RangeBound[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #51 (line in Coconut source)
        __slots__ = ()  #51 (line in Coconut source)
@deriving(Read)  #50 (line in Coconut source)
class PGRange(_coconut_data_fields_PGRange[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #51 (line in Coconut source)
    """
    data PGRange a = PGRange (RangeBound a) (RangeBound a)
    -- any two empty ranges are equal
    """  #55 (line in Coconut source)

    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('lower', 'upper')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        lower: RangeBound[_coconut_typevar_A_1]  #51 (line in Coconut source)
        upper: RangeBound[_coconut_typevar_A_1]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lower, upper,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

    @_coconut_tco  #57 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  #57 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            return (isinstance)(other, PGRange) and (  #57 (line in Coconut source)
                (self.lower, self.upper) == (other.lower, other.upper)  #58 (line in Coconut source)
                or isEmpty(self)  #59 (line in Coconut source)
                and isEmpty(other))  #60 (line in Coconut source)
        else:  #57 (line in Coconut source)
            _coconut_tail_operand_0 = (isinstance)(other, PGRange)  #57 (line in Coconut source)
            if not _coconut_tail_operand_0:  #58 (line in Coconut source)
                return _coconut_tail_operand_0  #58 (line in Coconut source)
            _coconut_tail_operand_0 = (self.lower, self.upper) == (other.lower, other.upper)  #58 (line in Coconut source)
            if _coconut_tail_operand_0:  #59 (line in Coconut source)
                return _coconut_tail_operand_0  #59 (line in Coconut source)
            _coconut_tail_operand_0 = isEmpty(self)  #59 (line in Coconut source)
            if not _coconut_tail_operand_0:  #59 (line in Coconut source)
                return _coconut_tail_operand_0  #59 (line in Coconut source)
            return _coconut_tail_call_of(isEmpty)(other)  #59 (line in Coconut source)



    def __ne__(self, other: object) -> bool:  #63 (line in Coconut source)
        return not self == other  #63 (line in Coconut source)


    __hash__ = None  # type: ignore  #65 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> PGRange[_coconut_typevar_B_1]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(PGRange)(self.lower.__fmap__(func), self.upper.__fmap__(func))  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __toPGField__(self) -> Action:  #70 (line in Coconut source)
        return _coconut_tail_call_of(rangeToBuilder)(self)  #70 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def __fromPGField__(  #73 (line in Coconut source)
        f: Field,  #74 (line in Coconut source)
        value: Maybe[bytes],  #75 (line in Coconut source)
        tp: T.Any=T.Any  #76 (line in Coconut source)
        ) -> Conversion[T.Any]:  #77 (line in Coconut source)
        return _coconut_tail_call_of(fromFieldRange(fromField(tp)))(f, value)  #78 (line in Coconut source)


    #: empty :: PGRange a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lower', 'upper'))  #78 (line in Coconut source)

empty: PGRange[T.Any] = PGRange(PosInfinity(), NegInfinity())  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #85 (line in Coconut source)
    def isEmptyBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_A_2], Ordering], x: PGRange[_coconut_typevar_A_2]) -> bool:  #85 (line in Coconut source)
        """
    isEmptyBy :: (a -> a -> Ordering) -> PGRange a -> Bool
    """  #85 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #85 (line in Coconut source)
            if _coconut.isinstance(x, PGRange):  #85 (line in Coconut source)
                pass  #85 (line in Coconut source)
            else:  #85 (line in Coconut source)
                _coconut.match_must_be_total(x)  #85 (line in Coconut source)
        if _coconut.isinstance(x, PGRange) and _coconut.isinstance(x.lower, PosInfinity) and _coconut.bool():  #90 (line in Coconut source)
            return True  #90 (line in Coconut source)
        if _coconut.isinstance(x, PGRange) and _coconut.isinstance(x.upper, NegInfinity) and _coconut.bool():  #91 (line in Coconut source)
            return True  #91 (line in Coconut source)
        if _coconut.isinstance(x, PGRange) and _coconut.isinstance(x.lower, NegInfinity) and _coconut.bool():  #92 (line in Coconut source)
            return False  #92 (line in Coconut source)
        if _coconut.isinstance(x, PGRange) and _coconut.isinstance(x.upper, PosInfinity) and _coconut.bool():  #93 (line in Coconut source)
            return False  #93 (line in Coconut source)
        if _coconut.isinstance(x, PGRange) and _coconut.isinstance(x.lower, Inclusive) and _coconut.isinstance(x.upper, Inclusive) and _coconut.bool():  #94 (line in Coconut source)
            _coconut_case_x_2 = x.lower.x  #94 (line in Coconut source)
            y = x.upper.x  #94 (line in Coconut source)
            return cmp(_coconut_case_x_2, y) == GT()  #94 (line in Coconut source)
        if _coconut.isinstance(x, PGRange):  # type: ignore  #95 (line in Coconut source)
            lower = upper = _coconut_sentinel  # type: ignore  #95 (line in Coconut source)
            return cmp(lower.x, upper.x) != LT()  # type: ignore  #95 (line in Coconut source)


        raise _coconut.NotImplementedError  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    @_coconut_match_params('2 cmp, x', {"return": 'bool'})  #85 (line in Coconut source)
    def isEmptyBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """
    isEmptyBy :: (a -> a -> Ordering) -> PGRange a -> Bool
    """  #85 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        if not _coconut_match_check_1:  #90 (line in Coconut source)
            if not TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], PGRange if TYPE_CHECKING or _coconut_type(PGRange) is _coconut_type else _coconut_checkable(PGRange))) if _coconut_match_args_len == 2 else False  #90 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #90 (line in Coconut source)
                if _coconut_match_args_len == 2:  #90 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #90 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, PGRange if TYPE_CHECKING or _coconut_type(PGRange) is _coconut_type else _coconut_checkable(PGRange))):  #90 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, PGRange, 'PGRange', 2)  #90 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #90 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11[0]  #90 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_12, PosInfinity):  #90 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, PosInfinity, 'PosInfinity', 0)  #90 (line in Coconut source)
                                if _coconut_match_temp_13 is not None:  #90 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                        _coconut_match_check_1 = True  #90 (line in Coconut source)
                if _coconut_match_check_1:  #90 (line in Coconut source)

                    return True  #90 (line in Coconut source)

        if not _coconut_match_check_1:  #91 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #91 (line in Coconut source)
                if _coconut_match_args_len == 2:  #91 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #91 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, PGRange if TYPE_CHECKING or _coconut_type(PGRange) is _coconut_type else _coconut_checkable(PGRange))):  #91 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, PGRange, 'PGRange', 2)  #91 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #91 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15[1]  #91 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_16, NegInfinity):  #91 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, NegInfinity, 'NegInfinity', 0)  #91 (line in Coconut source)
                                if _coconut_match_temp_17 is not None:  #91 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                        _coconut_match_check_1 = True  #91 (line in Coconut source)
                if _coconut_match_check_1:  #91 (line in Coconut source)

                    return True  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #92 (line in Coconut source)
                if _coconut_match_args_len == 2:  #92 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #92 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, PGRange if TYPE_CHECKING or _coconut_type(PGRange) is _coconut_type else _coconut_checkable(PGRange))):  #92 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, PGRange, 'PGRange', 2)  #92 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #92 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #92 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_20, NegInfinity):  #92 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, NegInfinity, 'NegInfinity', 0)  #92 (line in Coconut source)
                                if _coconut_match_temp_21 is not None:  #92 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                        _coconut_match_check_1 = True  #92 (line in Coconut source)
                if _coconut_match_check_1:  #92 (line in Coconut source)

                    return False  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #93 (line in Coconut source)
                if _coconut_match_args_len == 2:  #93 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #93 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_22, PGRange if TYPE_CHECKING or _coconut_type(PGRange) is _coconut_type else _coconut_checkable(PGRange))):  #93 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, PGRange, 'PGRange', 2)  #93 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #93 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_23[1]  #93 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_24, PosInfinity):  #93 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, PosInfinity, 'PosInfinity', 0)  #93 (line in Coconut source)
                                if _coconut_match_temp_25 is not None:  #93 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                        _coconut_match_check_1 = True  #93 (line in Coconut source)
                if _coconut_match_check_1:  #93 (line in Coconut source)

                    return False  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #94 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("cmp" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                    _coconut_match_set_name_cmp = _coconut_match_args[0]  #94 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #94 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, PGRange if TYPE_CHECKING or _coconut_type(PGRange) is _coconut_type else _coconut_checkable(PGRange))):  #94 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_26, PGRange, 'PGRange', 2)  #94 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #94 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_temp_27[0]  #94 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_temp_27[1]  #94 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_28, Inclusive)) and (_coconut.isinstance(_coconut_match_temp_29, Inclusive)):  #94 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_28, Inclusive, 'Inclusive', 1)  #94 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_29, Inclusive, 'Inclusive', 1)  #94 (line in Coconut source)
                                if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #94 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_30[0]  #94 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_31[0]  #94 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                        _coconut_match_check_1 = True  #94 (line in Coconut source)
                if _coconut_match_check_1:  #94 (line in Coconut source)
                    cmp = _coconut_match_set_name_cmp  #94 (line in Coconut source)
                    x = _coconut_match_set_name_x  #94 (line in Coconut source)
                    y = _coconut_match_set_name_y  #94 (line in Coconut source)

                    return cmp(x, y) == GT()  #94 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #95 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  # type: ignore  #95 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("cmp" not in _coconut_match_kwargs):  # type: ignore  #95 (line in Coconut source)
                    _coconut_match_set_name_cmp = _coconut_match_args[0]  # type: ignore  #95 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1]  # type: ignore  #95 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_32, PGRange if TYPE_CHECKING or _coconut_type(PGRange) is _coconut_type else _coconut_checkable(PGRange))):  # type: ignore  #95 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_32, PGRange, 'PGRange', 2)  # type: ignore  #95 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  # type: ignore  #95 (line in Coconut source)
                            _coconut_match_set_name_lower = _coconut_match_temp_33[0]  # type: ignore  #95 (line in Coconut source)
                            _coconut_match_set_name_upper = _coconut_match_temp_33[1]  # type: ignore  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  # type: ignore  #95 (line in Coconut source)
                                _coconut_match_check_1 = True  # type: ignore  #95 (line in Coconut source)
                if _coconut_match_check_1:  # type: ignore  #95 (line in Coconut source)
                    cmp = _coconut_match_set_name_cmp  # type: ignore  #95 (line in Coconut source)
                    lower = _coconut_match_set_name_lower  # type: ignore  #95 (line in Coconut source)
                    upper = _coconut_match_set_name_upper  # type: ignore  #95 (line in Coconut source)

                    return cmp(lower.x, upper.x) != LT()  # type: ignore  #95 (line in Coconut source)



        if _coconut_match_check_1 is False:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isEmptyBy[A]', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)




@_coconut_tco  #98 (line in Coconut source)
def isEmpty(x: PGRange[T.Any]) -> bool:  #98 (line in Coconut source)
    """
    isEmpty :: Ord a => PGRange a -> Bool
    -- whether nothing can be in it, going by its ends: (1,2) isn't empty as
    --  far as this knows, though it's an empty int4range
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(isEmptyBy)(compare, x)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #98 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def containsBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_A_3], Ordering], x: PGRange[_coconut_typevar_A_3], y: _coconut_typevar_A_3) -> bool:  #107 (line in Coconut source)
    """
    containsBy :: (a -> a -> Ordering) -> PGRange a -> a -> Bool
    """  #110 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        return _is_above(cmp, x.lower, y) and _is_below(cmp, x.upper, y)  #111 (line in Coconut source)
    else:  #111 (line in Coconut source)
        _coconut_tail_operand_1 = _is_above(cmp, x.lower, y)  #111 (line in Coconut source)
        if not _coconut_tail_operand_1:  #111 (line in Coconut source)
            return _coconut_tail_operand_1  #111 (line in Coconut source)
        return _coconut_tail_call_of(_is_below)(cmp, x.upper, y)  #111 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(containsBy)  #107 (line in Coconut source)


if TYPE_CHECKING:  #114 (line in Coconut source)
    def _is_above(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], bound: RangeBound[T.Any], y: T.Any) -> bool:  #114 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #114 (line in Coconut source)
            if _coconut.isinstance(bound, NegInfinity) or _coconut.isinstance(bound, PosInfinity) or _coconut.isinstance(bound, Inclusive) or _coconut.isinstance(bound, Exclusive):  #114 (line in Coconut source)
                pass  #114 (line in Coconut source)
            else:  #114 (line in Coconut source)
                _coconut.match_must_be_total(bound)  #114 (line in Coconut source)
        if _coconut.isinstance(bound, NegInfinity):  #116 (line in Coconut source)
            return True  #116 (line in Coconut source)
        if _coconut.isinstance(bound, PosInfinity):  #117 (line in Coconut source)
            return False  #117 (line in Coconut source)
        if _coconut.isinstance(bound, Inclusive):  #118 (line in Coconut source)
            _coconut_case_x_3 = bound.x  #118 (line in Coconut source)
            return cmp(_coconut_case_x_3, y) != GT()  #118 (line in Coconut source)
        if _coconut.isinstance(bound, Exclusive):  #119 (line in Coconut source)
            _coconut_case_x_4 = bound.x  #119 (line in Coconut source)
            return cmp(_coconut_case_x_4, y) == LT()  #119 (line in Coconut source)


        raise _coconut.NotImplementedError  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    @_coconut_match_params('2 cmp, bound, y', {"cmp": '_coconut.typing.Callable[[T.Any, T.Any], Ordering]', "bound": 'RangeBound[T.Any]', "y": 'T.Any', "return": 'bool'})  #114 (line in Coconut source)
    def _is_above(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #114 (line in Coconut source)
        if not _coconut_match_check_2:  #116 (line in Coconut source)
            if _coconut_match_args_len == 3:  #116 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, NegInfinity):  #116 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_34, NegInfinity, 'NegInfinity', 0)  #116 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_2 = True  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)

                return True  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #117 (line in Coconut source)
            if _coconut_match_args_len == 3:  #117 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, PosInfinity):  #117 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_36, PosInfinity, 'PosInfinity', 0)  #117 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_2 = True  #117 (line in Coconut source)
            if _coconut_match_check_2:  #117 (line in Coconut source)

                return False  #117 (line in Coconut source)

        if not _coconut_match_check_2:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("cmp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #118 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Inclusive):  #118 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_38, Inclusive, 'Inclusive', 1)  #118 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_39  #118 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #118 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_40[0]  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_2 = True  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)
                y = _coconut_match_set_name_y  #118 (line in Coconut source)

                return cmp(x, y) != GT()  #118 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("cmp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #119 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Exclusive):  #119 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_match_temp_41, Exclusive, 'Exclusive', 1)  #119 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_42  #119 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_43[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_2 = True  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #119 (line in Coconut source)
                x = _coconut_match_set_name_x  #119 (line in Coconut source)
                y = _coconut_match_set_name_y  #119 (line in Coconut source)

                return cmp(x, y) == LT()  #119 (line in Coconut source)



        if _coconut_match_check_2 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_above', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




if TYPE_CHECKING:  #122 (line in Coconut source)
    def _is_below(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], bound: RangeBound[T.Any], y: T.Any) -> bool:  #122 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #122 (line in Coconut source)
            if _coconut.isinstance(bound, NegInfinity) or _coconut.isinstance(bound, PosInfinity) or _coconut.isinstance(bound, Inclusive) or _coconut.isinstance(bound, Exclusive):  #122 (line in Coconut source)
                pass  #122 (line in Coconut source)
            else:  #122 (line in Coconut source)
                _coconut.match_must_be_total(bound)  #122 (line in Coconut source)
        if _coconut.isinstance(bound, NegInfinity):  #124 (line in Coconut source)
            return False  #124 (line in Coconut source)
        if _coconut.isinstance(bound, PosInfinity):  #125 (line in Coconut source)
            return True  #125 (line in Coconut source)
        if _coconut.isinstance(bound, Inclusive):  #126 (line in Coconut source)
            _coconut_case_x_5 = bound.x  #126 (line in Coconut source)
            return cmp(y, _coconut_case_x_5) != GT()  #126 (line in Coconut source)
        if _coconut.isinstance(bound, Exclusive):  #127 (line in Coconut source)
            _coconut_case_x_6 = bound.x  #127 (line in Coconut source)
            return cmp(y, _coconut_case_x_6) == LT()  #127 (line in Coconut source)


        raise _coconut.NotImplementedError  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    @_coconut_match_params('2 cmp, bound, y', {"cmp": '_coconut.typing.Callable[[T.Any, T.Any], Ordering]', "bound": 'RangeBound[T.Any]', "y": 'T.Any', "return": 'bool'})  #122 (line in Coconut source)
    def _is_below(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #122 (line in Coconut source)
        if not _coconut_match_check_3:  #124 (line in Coconut source)
            if _coconut_match_args_len == 3:  #124 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, NegInfinity):  #124 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_match_temp_44, NegInfinity, 'NegInfinity', 0)  #124 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_3 = True  #124 (line in Coconut source)
            if _coconut_match_check_3:  #124 (line in Coconut source)

                return False  #124 (line in Coconut source)

        if not _coconut_match_check_3:  #125 (line in Coconut source)
            if _coconut_match_args_len == 3:  #125 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, PosInfinity):  #125 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_match_temp_46, PosInfinity, 'PosInfinity', 0)  #125 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_3 = True  #125 (line in Coconut source)
            if _coconut_match_check_3:  #125 (line in Coconut source)

                return True  #125 (line in Coconut source)

        if not _coconut_match_check_3:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("cmp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #126 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Inclusive):  #126 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_match_temp_48, Inclusive, 'Inclusive', 1)  #126 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_49  #126 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_50[0]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_3 = True  #126 (line in Coconut source)
            if _coconut_match_check_3:  #126 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)
                y = _coconut_match_set_name_y  #126 (line in Coconut source)

                return cmp(y, x) != GT()  #126 (line in Coconut source)

        if not _coconut_match_check_3:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("cmp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_set_name_cmp = _coconut_match_args[0]  #127 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1]  #127 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Exclusive):  #127 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_51, Exclusive, 'Exclusive', 1)  #127 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_52  #127 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_53[0]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_3 = True  #127 (line in Coconut source)
            if _coconut_match_check_3:  #127 (line in Coconut source)
                cmp = _coconut_match_set_name_cmp  #127 (line in Coconut source)
                x = _coconut_match_set_name_x  #127 (line in Coconut source)
                y = _coconut_match_set_name_y  #127 (line in Coconut source)

                return cmp(y, x) == LT()  #127 (line in Coconut source)



        if _coconut_match_check_3 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_below', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", bound='Ord', infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def contains(x: PGRange[_coconut_typevar_A_4], y: _coconut_typevar_A_4) -> bool:  #130 (line in Coconut source)
    """
    contains :: Ord a => PGRange a -> a -> Bool
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(containsBy)(compare, x, y)  #134 (line in Coconut source)


# As parameters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contains)  #130 (line in Coconut source)


if TYPE_CHECKING:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def _text_of(action: Action) -> bytes:  #140 (line in Coconut source)
        """The text of a parameter that isn't a range, without its quotes."""  #140 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Plain, 'Plain', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Escape, 'Escape', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
        if _coconut.isinstance(action, Plain):  #143 (line in Coconut source)
            sql = _coconut.data_fields_tuple(_coconut.fields_of(Plain)(action))[0]  #143 (line in Coconut source)
            return sql.strip(b"' ")  #143 (line in Coconut source)
        if _coconut.isinstance(action, Escape):  #144 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(Escape)(action))[0]  #144 (line in Coconut source)
            return text  #144 (line in Coconut source)
        raise TypeError(f"a range can't be of {action!r}")  #146 (line in Coconut source)


else:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    @_coconut_match_params('0 action', {"action": 'Action', "return": 'bytes'})  #140 (line in Coconut source)
    def _text_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #140 (line in Coconut source)
        """The text of a parameter that isn't a range, without its quotes."""  #140 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #140 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #140 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #140 (line in Coconut source)
        if not _coconut_match_check_4:  #143 (line in Coconut source)
            if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Plain if TYPE_CHECKING or _coconut_type(Plain) is _coconut_type else _coconut_checkable(Plain)):  #143 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Plain, 'Plain', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #143 (line in Coconut source)
                        _coconut_match_set_name_sql = _coconut_match_temp_55[0]  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_4 = True  #143 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #143 (line in Coconut source)
                        _coconut_match_check_4 = None  #143 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_54, Plain, 'Plain', 1, ())  #143 (line in Coconut source)
            if _coconut_match_check_4:  #143 (line in Coconut source)
                sql = _coconut_match_set_name_sql  #143 (line in Coconut source)

                return _coconut_tail_call_of(sql.strip)(b"' ")  #143 (line in Coconut source)

        if not _coconut_match_check_4:  #144 (line in Coconut source)
            if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, Escape if TYPE_CHECKING or _coconut_type(Escape) is _coconut_type else _coconut_checkable(Escape)):  #144 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, Escape, 'Escape', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_57[0]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_4 = True  #144 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #144 (line in Coconut source)
                        _coconut_match_check_4 = None  #144 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_56, Escape, 'Escape', 1, ())  #144 (line in Coconut source)
            if _coconut_match_check_4:  #144 (line in Coconut source)
                text = _coconut_match_set_name_text  #144 (line in Coconut source)

                return text  #144 (line in Coconut source)

        if not _coconut_match_check_4:  #145 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("action" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("action")  #145 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_58  #145 (line in Coconut source)
                if not _coconut_match_kwargs:  #145 (line in Coconut source)
                    _coconut_match_check_4 = True  #145 (line in Coconut source)
            if _coconut_match_check_4:  #145 (line in Coconut source)
                action = _coconut_match_set_name_action  #145 (line in Coconut source)

                raise TypeError(f"a range can't be of {action!r}")  #146 (line in Coconut source)



        if not _coconut_match_check_4:  #140 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _text_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #140 (line in Coconut source)




def _end(x: T.Any) -> bytes:  #149 (line in Coconut source)
    return b'"' + esc(_text_of(toField(x))) + b'"'  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end)  #149 (line in Coconut source)


if TYPE_CHECKING:  #152 (line in Coconut source)
    def _lower(bound: RangeBound[T.Any]) -> bytes:  #152 (line in Coconut source)

        if _coconut.isinstance(bound, Inclusive):  #154 (line in Coconut source)
            _coconut_case_x_7 = bound.x  #154 (line in Coconut source)
            return b"[" + _end(_coconut_case_x_7)  #154 (line in Coconut source)
        if _coconut.isinstance(bound, Exclusive):  #155 (line in Coconut source)
            _coconut_case_x_8 = bound.x  #155 (line in Coconut source)
            return b"(" + _end(_coconut_case_x_8)  #155 (line in Coconut source)
        return b"["  #156 (line in Coconut source)


else:  #152 (line in Coconut source)
    @_coconut_match_params('1 bound', {"bound": 'RangeBound[T.Any]', "return": 'bytes'})  #152 (line in Coconut source)
    def _lower(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        if not _coconut_match_check_5:  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, Inclusive):  #154 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_data_fields(_coconut_match_temp_59, Inclusive, 'Inclusive', 1)  #154 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #154 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_60[0]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_5 = True  #154 (line in Coconut source)
            if _coconut_match_check_5:  #154 (line in Coconut source)
                x = _coconut_match_set_name_x  #154 (line in Coconut source)

                return b"[" + _end(x)  #154 (line in Coconut source)

        if not _coconut_match_check_5:  #155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, Exclusive):  #155 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_data_fields(_coconut_match_temp_61, Exclusive, 'Exclusive', 1)  #155 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #155 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_62[0]  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_5 = True  #155 (line in Coconut source)
            if _coconut_match_check_5:  #155 (line in Coconut source)
                x = _coconut_match_set_name_x  #155 (line in Coconut source)

                return b"(" + _end(x)  #155 (line in Coconut source)

        if not _coconut_match_check_5:  #156 (line in Coconut source)
            if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_5 = True  #156 (line in Coconut source)
            if _coconut_match_check_5:  #156 (line in Coconut source)

                return b"["  #156 (line in Coconut source)



        if _coconut_match_check_5 is False:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lower', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)




if TYPE_CHECKING:  #159 (line in Coconut source)
    def _upper(bound: RangeBound[T.Any]) -> bytes:  #159 (line in Coconut source)

        if _coconut.isinstance(bound, Inclusive):  #161 (line in Coconut source)
            _coconut_case_x_9 = bound.x  #161 (line in Coconut source)
            return _end(_coconut_case_x_9) + b"]"  #161 (line in Coconut source)
        if _coconut.isinstance(bound, Exclusive):  #162 (line in Coconut source)
            _coconut_case_x_10 = bound.x  #162 (line in Coconut source)
            return _end(_coconut_case_x_10) + b")"  #162 (line in Coconut source)
        return b"]"  #163 (line in Coconut source)


else:  #159 (line in Coconut source)
    @_coconut_match_params('1 bound', {"bound": 'RangeBound[T.Any]', "return": 'bytes'})  #159 (line in Coconut source)
    def _upper(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #159 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
        if not _coconut_match_check_6:  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, Inclusive):  #161 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_data_fields(_coconut_match_temp_63, Inclusive, 'Inclusive', 1)  #161 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_64[0]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_6 = True  #161 (line in Coconut source)
            if _coconut_match_check_6:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)

                return _end(x) + b"]"  #161 (line in Coconut source)

        if not _coconut_match_check_6:  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, Exclusive):  #162 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_data_fields(_coconut_match_temp_65, Exclusive, 'Exclusive', 1)  #162 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_66[0]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_6 = True  #162 (line in Coconut source)
            if _coconut_match_check_6:  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  #162 (line in Coconut source)

                return _end(x) + b")"  #162 (line in Coconut source)

        if not _coconut_match_check_6:  #163 (line in Coconut source)
            if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_6 = True  #163 (line in Coconut source)
            if _coconut_match_check_6:  #163 (line in Coconut source)

                return b"]"  #163 (line in Coconut source)



        if _coconut_match_check_6 is False:  #159 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _upper', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)




@_coconut_tco  #166 (line in Coconut source)
def rangeToBuilder(x: PGRange[T.Any]) -> Action:  #166 (line in Coconut source)
    """
    rangeToBuilder :: Ord a => (a -> Builder) -> PGRange a -> Builder
    -- (which here is the parameter that a range of anything that can be one is)
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(Escape)(b"empty" if isEmpty(x) else _lower(x.lower) + b"," + _upper(x.upper))  #171 (line in Coconut source)


# As results:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rangeToBuilder)  #166 (line in Coconut source)


_RANGE = _re.compile(  #177 (line in Coconut source)
    br'([\[(])(?:"((?:[^"\\]|\\.|"")*)"|([^",]*)),(?:"((?:[^"\\]|\\.|"")*)"|([^"\])]*))([\])])',  #178 (line in Coconut source)
    _re.DOTALL)  #179 (line in Coconut source)
_ESCAPED = _re.compile(br'\\(.)|"(")', _re.DOTALL)  #181 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def _unescaped(quoted: _coconut.typing.Optional[bytes], plain: _coconut.typing.Optional[bytes]) -> bytes:  #184 (line in Coconut source)
    if quoted is None:  #186 (line in Coconut source)
        return (b""  #185 (line in Coconut source)
            if plain is None  #186 (line in Coconut source)
            else plain)  #187 (line in Coconut source)
    return _coconut_tail_call_of(_ESCAPED.sub)(lambda found: (found[2] if (__coconut_none_coalesce_0__ := found[1])  #187 (line in Coconut source)
        is None  #186 (line in Coconut source)
        else __coconut_none_coalesce_0__), quoted)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unescaped)  #184 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def _bound(  #191 (line in Coconut source)
    parser: FieldParser[T.Any],  #192 (line in Coconut source)
    f: Field,  #193 (line in Coconut source)
    end: bytes,  #194 (line in Coconut source)
    is_exclusive: bool,  #195 (line in Coconut source)
    infinite: RangeBound[T.Any]  #196 (line in Coconut source)
    ) -> Conversion[RangeBound[T.Any]]:  #197 (line in Coconut source)
    if end == b"":  #200 (line in Coconut source)
        return _coconut_tail_call_of(Ok)(infinite)  #199 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(Exclusive if is_exclusive else Inclusive, parser(f, Just(end)))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bound)  #191 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def _parsed(  #205 (line in Coconut source)
    parser: FieldParser[T.Any],  #206 (line in Coconut source)
    f: Field,  #207 (line in Coconut source)
    subtype: TypeInfo,  #208 (line in Coconut source)
    text: bytes  #209 (line in Coconut source)
    ) -> Conversion[PGRange[T.Any]]:  #210 (line in Coconut source)
    if text == b"empty":  #211 (line in Coconut source)
        return _coconut_tail_call_of(Ok)(empty)  #212 (line in Coconut source)
    found = _RANGE.fullmatch(text)  #213 (line in Coconut source)
    if found is None:  #214 (line in Coconut source)
        return _coconut_tail_call_of(returnError)(ConversionFailed, f, f"not a range: {text!r}", PGRange)  #215 (line in Coconut source)
    of_end = f._replace(typeOid=subtype.typoid)  #216 (line in Coconut source)
    lower = _bound(  #217 (line in Coconut source)
        parser, of_end, _unescaped(found[2], found[3]), found[1] == b"(", NegInfinity())  #218 (line in Coconut source)
    upper = _bound(  #220 (line in Coconut source)
        parser, of_end, _unescaped(found[4], found[5]), found[6] == b")", PosInfinity())  #221 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(PGRange, lower, upper)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #205 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #226 (line in Coconut source)

def fromFieldRange(parser: FieldParser[_coconut_typevar_A_5]) -> FieldParser[PGRange[_coconut_typevar_A_5]]:  #226 (line in Coconut source)
    """
    fromFieldRange :: Typeable a => FieldParser a -> FieldParser (PGRange a)
    -- a range whose ends are converted with parser
    """  #230 (line in Coconut source)

    @_coconut_tco  #232 (line in Coconut source)
    def parse(f: Field, value: Maybe[bytes]) -> Conversion[PGRange[_coconut_typevar_A_5]]:  #232 (line in Coconut source)
        _coconut_case_match_to_0 = (typeInfo(f), value)  #233 (line in Coconut source)
        if not TYPE_CHECKING:  #234 (line in Coconut source)
            _coconut_match_temp_67 = _coconut_sentinel  #234 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #234 (line in Coconut source)
        if not TYPE_CHECKING:  #234 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #234 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #234 (line in Coconut source)
            if TYPE_CHECKING:  #234 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #234 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #234 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #234 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_case_match_to_0[0]  #234 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_case_match_to_0[1]  #234 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_68, Range if TYPE_CHECKING or _coconut_type(Range) is _coconut_type else _coconut_checkable(Range))) and (_coconut.isinstance(_coconut_match_temp_69, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #234 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_68, Range, 'Range', 5)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_69, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    if (_coconut_match_temp_67 is not None) and (_coconut_match_temp_70 is not None):  #234 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #234 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #234 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Range(_, _, _, _, _), Nothing())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #234 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #234 (line in Coconut source)
            return _coconut_tail_call_of(returnError)(UnexpectedNull, f, "", PGRange)  #235 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #236 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #236 (line in Coconut source)
                if TYPE_CHECKING:  #236 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #236 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #236 (line in Coconut source)
                    _coconut_match_set_name_subtype = _coconut.unmatched  #236 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut.unmatched  #236 (line in Coconut source)
                    subtype = _coconut.unmatched  #236 (line in Coconut source)
                    text = _coconut.unmatched  #236 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #236 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_case_match_to_0[0]  #236 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_case_match_to_0[1]  #236 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_67 is _coconut_match_temp_71 or _coconut.isinstance(_coconut_match_temp_71, Range if TYPE_CHECKING or _coconut_type(Range) is _coconut_type else _coconut_checkable(Range)))) and (_coconut.isinstance(_coconut_match_temp_72, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #236 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_71, Range, 'Range', 5) if TYPE_CHECKING or _coconut_match_temp_67 is not _coconut_match_temp_71 else _coconut_match_temp_71  # type: _coconut_matched_fields  #236 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_72, Just, 'Just', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                        if (_coconut_match_temp_73 is not None) and (_coconut_match_temp_74 is not None):  #236 (line in Coconut source)
                            _coconut_match_set_name_subtype = _coconut_match_temp_73[4]  #236 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_74[0]  #236 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #236 (line in Coconut source)
                if _coconut_case_match_check_0:  #236 (line in Coconut source)
                    subtype = _coconut_match_set_name_subtype  #236 (line in Coconut source)
                    text = _coconut_match_set_name_text  #236 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #236 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Range(_, _, _, _, subtype), Just(text))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #236 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #236 (line in Coconut source)
                return _coconut_tail_call_of(_parsed)(parser, f, subtype, text)  #237 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #238 (line in Coconut source)
            return _coconut_tail_call_of(returnError)(Incompatible, f, "not a range", PGRange)  #239 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse, None, lambda: {"Field": lambda: Field, "Maybe": lambda: Maybe, "bytes": lambda: bytes, "Conversion": lambda: Conversion, "PGRange": lambda: PGRange, "_coconut_typevar_A_5": lambda: _coconut_typevar_A_5})  #232 (line in Coconut source)


    return parse  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFieldRange)  #226 (line in Coconut source)


__all__ = [  #244 (line in Coconut source)
    "RangeBound",  #245 (line in Coconut source)
    "NegInfinity",  #246 (line in Coconut source)
    "Inclusive",  #247 (line in Coconut source)
    "Exclusive",  #248 (line in Coconut source)
    "PosInfinity",  #249 (line in Coconut source)
    "PGRange",  #250 (line in Coconut source)
    "empty",  #251 (line in Coconut source)
    "isEmptyBy",  #252 (line in Coconut source)
    "isEmpty",  #253 (line in Coconut source)
    "containsBy",  #254 (line in Coconut source)
    "contains",  #255 (line in Coconut source)
    "rangeToBuilder",  #256 (line in Coconut source)
    "fromFieldRange"]  #257 (line in Coconut source)
