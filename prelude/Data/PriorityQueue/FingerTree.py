#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaa6806eb

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/PriorityQueue/FingerTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.PriorityQueue.FingerTree (the fingertree package): priority queues that
are fair: values with the same priority come out in the order in which they
were added.

    q = fromList([(2, "eat"), (1, "cook"), (2, "wash up")])
    minView(q) == Just(("cook", fromList([(2, "eat"), (2, "wash up")])))

insert, add, and minView take logarithmic time at most, as does union.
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.show import showParen  #15 (line in Coconut source)
from prelude.base.show import showsPrec  #15 (line in Coconut source)
from prelude.base.show import showString  #15 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
import prelude.Data.FingerTree as F  #17 (line in Coconut source)


class _coconut_union__Prio(_coconut.union_base):  #20 (line in Coconut source)
    """The first entry with the least key, if any."""  #21 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_NoPrio], _coconut.typing.Type[_Prio_]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Prio]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('_NoPrio', '_Prio_')  #20 (line in Coconut source)

    @staticmethod  #25 (line in Coconut source)
    def __mempty__() -> _Prio:  #26 (line in Coconut source)
        return _NoPrio()  #26 (line in Coconut source)


    if TYPE_CHECKING:  #28 (line in Coconut source)
        def __mappend__(self: _Prio, other: _Prio) -> _Prio:  # pyright: ignore[reportGeneralTypeIssues]  #28 (line in Coconut source)

            if _coconut.isinstance(other, _NoPrio):  #30 (line in Coconut source)
                return self  #30 (line in Coconut source)
            if _coconut.isinstance(self, _NoPrio):  #31 (line in Coconut source)
                return other  #31 (line in Coconut source)
            if _coconut.isinstance(self, _Prio_) and _coconut.isinstance(other, _Prio_):  #32 (line in Coconut source)
                k1 = self.key  #32 (line in Coconut source)
                _coconut_case_self_0 = self  #32 (line in Coconut source)
                k2 = other.key  #32 (line in Coconut source)
                if k1 <= k2:  #32 (line in Coconut source)
                    return _coconut_case_self_0  #32 (line in Coconut source)
            return other  #33 (line in Coconut source)


    else:  #28 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": '_Prio', "return": '_Prio'}, classdict=_coconut.locals())  #28 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #28 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #28 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #28 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #28 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #28 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #28 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #28 (line in Coconut source)
            if not _coconut_match_check_0:  #30 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #30 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #30 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #30 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, _NoPrio):  #30 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _NoPrio and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, _NoPrio, '_NoPrio', 0)  #30 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #30 (line in Coconut source)
                            if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                _coconut_match_check_0 = True  #30 (line in Coconut source)
                if _coconut_match_check_0:  #30 (line in Coconut source)
                    self = _coconut_match_set_name_self  #30 (line in Coconut source)

                    return self  #30 (line in Coconut source)

            if not _coconut_match_check_0:  #31 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #31 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #31 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, _NoPrio):  #31 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _NoPrio and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, _NoPrio, '_NoPrio', 0)  #31 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_3  #31 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #31 (line in Coconut source)
                            if not _coconut_match_kwargs:  #31 (line in Coconut source)
                                _coconut_match_check_0 = True  #31 (line in Coconut source)
                if _coconut_match_check_0:  #31 (line in Coconut source)
                    other = _coconut_match_set_name_other  #31 (line in Coconut source)

                    return other  #31 (line in Coconut source)

            if not _coconut_match_check_0:  #32 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #32 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #32 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #32 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #32 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #32 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_5, _Prio_)) and (_coconut.isinstance(_coconut_match_temp_6, _Prio_)):  #32 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Prio_ and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, _Prio_, '_Prio_', 2)  #32 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Prio_ and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, _Prio_, '_Prio_', 2)  #32 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #32 (line in Coconut source)
                            _coconut_match_set_name_k1 = _coconut_match_temp_7[0]  #32 (line in Coconut source)
                            _coconut_match_set_name_k2 = _coconut_match_temp_8[0]  #32 (line in Coconut source)
                            if not _coconut_match_kwargs:  #32 (line in Coconut source)
                                _coconut_match_check_0 = True  #32 (line in Coconut source)
                if _coconut_match_check_0:  #32 (line in Coconut source)
                    self = _coconut_match_set_name_self  #32 (line in Coconut source)
                    k1 = _coconut_match_set_name_k1  #32 (line in Coconut source)
                    k2 = _coconut_match_set_name_k2  #32 (line in Coconut source)
                    if k1 <= k2:  #32 (line in Coconut source)

                        return self  #32 (line in Coconut source)
                    else:  #32 (line in Coconut source)
                        _coconut_match_check_0 = False  #32 (line in Coconut source)

            if not _coconut_match_check_0:  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #33 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #33 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_9  #33 (line in Coconut source)
                    if not _coconut_match_kwargs:  #33 (line in Coconut source)
                        _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    other = _coconut_match_set_name_other  #33 (line in Coconut source)

                    return other  #33 (line in Coconut source)



            if _coconut_match_check_0 is False:  #28 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #28 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #20 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Prio = _coconut.class_named(_coconut_py_str('_Prio'))(_coconut_union__Prio)  #20 (line in Coconut source)
class _NoPrio(_coconut_union__Prio, _coconut.collections.namedtuple("_NoPrio", ()), _coconut.union_variant):  #22 (line in Coconut source)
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

class _Prio_(_coconut_union__Prio, _coconut.NamedTuple("_Prio_", [("key", 'T.Any'), ("value", 'T.Any')]), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('key', 'value')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        key: T.Any  #23 (line in Coconut source)
        value: T.Any  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #23 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    _Prio: _coconut.typing.TypeAlias = _NoPrio | _Prio_  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union__Prio.__union_variants__ = (_NoPrio, _Prio_)  #20 (line in Coconut source)
    _coconut_union__Prio.__union__ = _coconut_union__Prio  #20 (line in Coconut source)
    _Prio = _coconut_union__Prio  #20 (line in Coconut source)

class _Entry(_coconut.NamedTuple("_Entry", [("key", 'T.Any'), ("value", 'T.Any')])):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('key', 'value')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        key: T.Any  #36 (line in Coconut source)
        value: T.Any  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    def __measure__(self) -> _Prio:  #37 (line in Coconut source)
        return _Prio_(self.key, self.value)  #37 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #37 (line in Coconut source)

_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_K2_0 = _coconut.typing.TypeVar("_coconut_typevar_K2_0", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #83 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_fields_PQueue(_coconut.data_own.lt, _coconut.data_own.contains, _coconut.data_own.getitem, _coconut.typing.Tuple['_coconut_typevar_A_0', ...], _coconut.data_fields_of[_coconut.typing.Tuple['T.Any']], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #41 (line in Coconut source)
        __match_args__ = ('entries',)  #41 (line in Coconut source)
        def __new__(cls, entries: 'T.Any') -> 'PQueue[_coconut.typing.Any, _coconut.typing.Any]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def entries(self) -> 'T.Any':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    class _coconut_data_fields_PQueue(_coconut.NamedTuple("PQueue", [("entries", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #41 (line in Coconut source)
        __slots__ = ()  #41 (line in Coconut source)
@derive_data_methods  #40 (line in Coconut source)
class PQueue(_coconut_data_fields_PQueue[_coconut_typevar_K_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #41 (line in Coconut source)
    """
    data PQueue k v
    -- iterating gives the values, in ascending order of their priorities
    """  #45 (line in Coconut source)

    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('entries',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        entries: T.Any  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

    def assocs(self) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut_typevar_A_0])]:  #47 (line in Coconut source)
        return [*unfold(_next, self),]  #47 (line in Coconut source)


    def __iter__(self) -> T.Iterator[_coconut_typevar_A_0]:  #49 (line in Coconut source)
        return (x for _, x in self.assocs())  #49 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #51 (line in Coconut source)
        return [*self,]  #51 (line in Coconut source)


    def __len__(self) -> int:  #53 (line in Coconut source)
        return len(self.entries)  #53 (line in Coconut source)


    def __bool__(self) -> bool:  #55 (line in Coconut source)
        return bool(self.entries)  #55 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #57 (line in Coconut source)
        return [*self,][i]  #57 (line in Coconut source)


    def __contains__(self, x: T.Any) -> bool:  #59 (line in Coconut source)
        return x in [*self,]  #59 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #61 (line in Coconut source)
        return ((isinstance)(other, PQueue) and self.assocs() == other.assocs())  #62 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #65 (line in Coconut source)
        return self.assocs() < other.assocs()  #65 (line in Coconut source)


    def __hash__(self) -> int:  #67 (line in Coconut source)
        return hash(tuple(self.assocs()))  #67 (line in Coconut source)


    def __repr__(self) -> str:  #69 (line in Coconut source)
        return f"fromList({self.assocs()!r})"  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #71 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #71 (line in Coconut source)
            d > 10, _coconut_base_compose(showsPrec(11, self.assocs()), (showString("fromList "), 0, False)))  #72 (line in Coconut source)


    @staticmethod  #75 (line in Coconut source)
    def __mempty__() -> PQueue[T.Any, T.Any]:  #76 (line in Coconut source)
        return empty  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __mappend__(self, other: PQueue[_coconut_typevar_K2_0, _coconut_typevar_B_0]) -> PQueue[_coconut.Union[_coconut_typevar_K_0, _coconut_typevar_K2_0], _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #78 (line in Coconut source)
        return _coconut_tail_call_of(union_)(self, other)  #81 (line in Coconut source)


    @_coconut_tco  #83 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> PQueue[_coconut_typevar_K_0, _coconut_typevar_B_1]:  #83 (line in Coconut source)
        def _coconut_lambda_0(entry: T.Any):  #86 (line in Coconut source)
            return _Entry(entry.key, func(entry.value))  #86 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #84 (line in Coconut source)
                lambda: {"T": lambda: T})  #86 (line in Coconut source)



        return _coconut_tail_call_of(PQueue)(  #84 (line in Coconut source)
            F.fmap_(  #85 (line in Coconut source)
                (_coconut_lambda_0),  #86 (line in Coconut source)
                self.entries))  #87 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=  #84 (line in Coconut source)
            ('entries',))  #87 (line in Coconut source)

if TYPE_CHECKING:  #92 (line in Coconut source)
    def _next(q: PQueue) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), PQueue])]:  #92 (line in Coconut source)
        """minViewWithKey, for unfold."""  #92 (line in Coconut source)

        if _coconut.bool():  #95 (line in Coconut source)
            _coconut_case_q_0 = _coconut_sentinel  #95 (line in Coconut source)
            return None  #95 (line in Coconut source)
        _coconut_case_q_1 = _coconut_sentinel  #96 (line in Coconut source)
        _coconut_where_prio_0 = F.measure(_coconut_case_q_1.entries)  #97 (line in Coconut source)
        _coconut_where_least_0 = (_coconut_where_prio_0.key, _coconut_where_prio_0.value)  #98 (line in Coconut source)
        _coconut_where_before_0, _coconut_where_first_and_after_0 = F.split(  #99 (line in Coconut source)
            lambda p: (_coconut.isinstance)(p, _Prio_) and p.key <= _coconut_where_prio_0.key, _coconut_case_q_1.entries)  #100 (line in Coconut source)
        _coconut_where_after_0 = (((F.viewl)(_coconut_where_first_and_after_0)).tail)  # type: ignore  #102 (line in Coconut source)


        #: empty :: Ord k => PQueue k v
        return (_coconut_where_least_0, PQueue(F.append(_coconut_where_before_0, _coconut_where_after_0)))  #96 (line in Coconut source)

else:  #92 (line in Coconut source)
    @_coconut_match_params('0 q', {"q": 'PQueue', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), PQueue])]'})  #92 (line in Coconut source)
    def _next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
        """minViewWithKey, for unfold."""  #92 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not _coconut_match_check_1:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("q" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("q")  #95 (line in Coconut source)
                if (null)(_coconut_match_temp_10):  #95 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_10  #95 (line in Coconut source)
                    if not _coconut_match_kwargs:  #95 (line in Coconut source)
                        _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                q = _coconut_match_set_name_q  #95 (line in Coconut source)

                return None  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("q" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("q")  #96 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_11  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                q = _coconut_match_set_name_q  #96 (line in Coconut source)

                _coconut_where_prio_0 = F.measure(q.entries)  #97 (line in Coconut source)
                _coconut_where_least_0 = (_coconut_where_prio_0.key, _coconut_where_prio_0.value)  #98 (line in Coconut source)
                _coconut_where_before_0, _coconut_where_first_and_after_0 = F.split(  #99 (line in Coconut source)
                    lambda p: (_coconut.isinstance)(p, _Prio_) and p.key <= _coconut_where_prio_0.key, q.entries)  #100 (line in Coconut source)
                _coconut_where_after_0 = (((F.viewl)(_coconut_where_first_and_after_0)).tail)  # type: ignore  #102 (line in Coconut source)



                return (_coconut_where_least_0, PQueue(F.append(_coconut_where_before_0, _coconut_where_after_0)))  #96 (line in Coconut source)


        if _coconut_match_check_1 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




empty: PQueue[T.Any, T.Any] = PQueue(F.empty)  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def singleton(key: _coconut_typevar_K_1, x: _coconut_typevar_A_1) -> PQueue[_coconut_typevar_K_1, _coconut_typevar_A_1]:  #113 (line in Coconut source)
    """
    singleton :: Ord k => k -> v -> PQueue k v
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(PQueue)(F.singleton(_Entry(key, x)))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #113 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_K2_1 = _coconut.typing.TypeVar("_coconut_typevar_K2_1", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def insert(key: _coconut_typevar_K2_1, x: _coconut_typevar_B_2, q: PQueue[_coconut_typevar_K_2, _coconut_typevar_A_2]) -> PQueue[_coconut.Union[_coconut_typevar_K_2, _coconut_typevar_K2_1], _coconut.Union[_coconut_typevar_A_2, _coconut_typevar_B_2]]:  #120 (line in Coconut source)
    """
    insert :: Ord k => k -> v -> PQueue k v -> PQueue k v
    -- x comes out before any values that have the same priority
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(PQueue)(F.cons(_Entry(key, x), q.entries))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #120 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_K2_2 = _coconut.typing.TypeVar("_coconut_typevar_K2_2", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def add(key: _coconut_typevar_K2_2, x: _coconut_typevar_B_3, q: PQueue[_coconut_typevar_K_3, _coconut_typevar_A_3]) -> PQueue[_coconut.Union[_coconut_typevar_K_3, _coconut_typevar_K2_2], _coconut.Union[_coconut_typevar_A_3, _coconut_typevar_B_3]]:  #128 (line in Coconut source)
    """
    add :: Ord k => k -> v -> PQueue k v -> PQueue k v
    -- x comes out after any values that have the same priority
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(PQueue)(F.snoc(q.entries, _Entry(key, x)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #128 (line in Coconut source)


_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_K2_3 = _coconut.typing.TypeVar("_coconut_typevar_K2_3", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def union_(a: PQueue[_coconut_typevar_K_4, _coconut_typevar_A_4], b: PQueue[_coconut_typevar_K2_3, _coconut_typevar_B_4]) -> PQueue[_coconut.Union[_coconut_typevar_K_4, _coconut_typevar_K2_3], _coconut.Union[_coconut_typevar_A_4, _coconut_typevar_B_4]]:  #136 (line in Coconut source)
    """
    union :: Ord k => PQueue k v -> PQueue k v -> PQueue k v
    -- (union is a keyword in Coconut)
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(PQueue)(F.append(a.entries, b.entries))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union_)  #136 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def fromList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_K_5, _coconut_typevar_A_5])]) -> PQueue[_coconut_typevar_K_5, _coconut_typevar_A_5]:  #144 (line in Coconut source)
    """
    fromList :: Ord k => [(k, v)] -> PQueue k v
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(PQueue)(F.fromList(starmap(_Entry, items)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def null(q: PQueue[T.Any, T.Any]) -> bool:  #151 (line in Coconut source)
    """
    null :: Ord k => PQueue k v -> Bool
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(F.null)(q.entries)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #151 (line in Coconut source)


_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def minViewWithKey(q: PQueue[_coconut_typevar_K_6, _coconut_typevar_A_6]) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_K_6, _coconut_typevar_A_6]), PQueue[_coconut_typevar_K_6, _coconut_typevar_A_6]])]:  #158 (line in Coconut source)
    """
    minViewWithKey :: Ord k => PQueue k v -> Maybe ((k, v), PQueue k v)
    -- the least priority and its value, and the rest of the queue
    """  #162 (line in Coconut source)
    _coconut_where_view_0 = _next(q)  #164 (line in Coconut source)


    if _coconut_where_view_0 is None:  #163 (line in Coconut source)
        return nothing  #163 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_coconut_where_view_0)  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(minViewWithKey)  #158 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #167 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def minView(q: PQueue[_coconut_typevar_K_7, _coconut_typevar_A_7]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_7, PQueue[_coconut_typevar_K_7, _coconut_typevar_A_7]])]:  #167 (line in Coconut source)
    """
    minView :: Ord k => PQueue k v -> Maybe (v, PQueue k v)
    """  #170 (line in Coconut source)
    if TYPE_CHECKING:  #171 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((x, rest)) for [_coconut_lambda_arg_0_0, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [_coconut_wildcard, x] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #171 (line in Coconut source)
    else:  #171 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #171 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #171 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #171 (line in Coconut source)
                x = _coconut.unmatched  #171 (line in Coconut source)
                rest = _coconut.unmatched  #171 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #171 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((_, x), rest))', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_args[0]  #171 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #171 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((_, x), rest))', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_temp_12[0]  #171 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_12[1]  #171 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #171 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((_, x), rest))', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_13[1]  #171 (line in Coconut source)
            if _coconut_match_kwargs:  #171 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (((_, x), rest))', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)
            x = _coconut_match_set_name_x  #171 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #171 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #171 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((_, x), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #171 (line in Coconut source)
            return (x, rest)  #171 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((x, rest)) for [_coconut_lambda_arg_0_0, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [_coconut_wildcard, x] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), minViewWithKey(q))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minView)  #167 (line in Coconut source)


__all__ = [  #174 (line in Coconut source)
    "insert",  #175 (line in Coconut source)
    "PQueue",  #176 (line in Coconut source)
    "empty",  #177 (line in Coconut source)
    "singleton",  #178 (line in Coconut source)
    "add",  #179 (line in Coconut source)
    "union_",  #180 (line in Coconut source)
    "fromList",  #181 (line in Coconut source)
    "null",  #182 (line in Coconut source)
    "minViewWithKey",  #183 (line in Coconut source)
    "minView"]  #184 (line in Coconut source)
