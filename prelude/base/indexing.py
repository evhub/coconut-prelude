#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x85e5304c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/base/indexing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Indexing for every container: (!) and (!?) work on lists (any iterable),
Maps, arrays, Seqs, and Vectors, and on any type with an __at__ and an
__atMaybe__ method. (Haskell has one of each per module, told apart by
qualified imports, which Coconut's operators can't have.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
import collections.abc as _abc  #9 (line in Coconut source)

from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.base.instances import defines  #12 (line in Coconut source)
from prelude.base.instances import method  #12 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    @_coconut_tco  #15 (line in Coconut source)
    def index(xs: T.Any, i: T.Any) -> T.Any:  #15 (line in Coconut source)
        """
    (!) :: container -> index -> element
    -- raises an error if there's nothing at that index
    """  #15 (line in Coconut source)

        _coconut_case_xs_0 = xs  #21 (line in Coconut source)
        _coconut_case_i_0 = i  #21 (line in Coconut source)
        if (defines)(_coconut_case_xs_0, "__at__"):  #21 (line in Coconut source)
            return method(_coconut_case_xs_0, "__at__")(_coconut_case_i_0)  #21 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #22 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  #23 (line in Coconut source)
            m = _coconut_sentinel  #22 (line in Coconut source)
            k = i  #23 (line in Coconut source)
            return (m[k] if k in m else error("Map.!: given key is not an element in the map"))  #23 (line in Coconut source)
        _coconut_case_xs_1 = _coconut_sentinel  #25 (line in Coconut source)
        _coconut_case_i_1 = i  #25 (line in Coconut source)
        if _coconut_case_i_1 < 0:  #25 (line in Coconut source)
            raise IndexError("Prelude.!!: negative index")  #26 (line in Coconut source)
        _coconut_case_xs_2 = _coconut_sentinel  #27 (line in Coconut source)
        return _coconut_iter_getitem(_coconut_case_xs_2, i)  #27 (line in Coconut source)


else:  #15 (line in Coconut source)
    @_coconut_tco  #15 (line in Coconut source)
    @_coconut_match_params('0 xs, i', {"xs": 'T.Any', "i": 'T.Any', "return": 'T.Any'})  #15 (line in Coconut source)
    def index(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #15 (line in Coconut source)
        """
    (!) :: container -> index -> element
    -- raises an error if there's nothing at that index
    """  #15 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #15 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #15 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #15 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #15 (line in Coconut source)
        if not _coconut_match_check_0:  #21 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #21 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #21 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #21 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #21 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_0  #21 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_1  #21 (line in Coconut source)
                if not _coconut_match_kwargs:  #21 (line in Coconut source)
                    _coconut_match_check_0 = True  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #21 (line in Coconut source)
                i = _coconut_match_set_name_i  #21 (line in Coconut source)
                if (defines)(xs, "__at__"):  #21 (line in Coconut source)

                    return _coconut_tail_call_of(method(xs, "__at__"))(i)  #21 (line in Coconut source)
                else:  #21 (line in Coconut source)
                    _coconut_match_check_0 = False  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #22 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #22 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #22 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #22 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #22 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, _abc.Mapping):  #22 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_2  #22 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_3  #22 (line in Coconut source)
                    if not _coconut_match_kwargs:  #22 (line in Coconut source)
                        _coconut_match_check_0 = True  #22 (line in Coconut source)
            if _coconut_match_check_0:  #22 (line in Coconut source)
                m = _coconut_match_set_name_m  #22 (line in Coconut source)
                k = _coconut_match_set_name_k  #22 (line in Coconut source)

                if k in m:  #23 (line in Coconut source)
                    return m[k]  #23 (line in Coconut source)
                return _coconut_tail_call_of(error)("Map.!: given key is not an element in the map")  #23 (line in Coconut source)

        if not _coconut_match_check_0:  #25 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #25 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #25 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #25 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #25 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_4  #25 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_5  #25 (line in Coconut source)
                if not _coconut_match_kwargs:  #25 (line in Coconut source)
                    _coconut_match_check_0 = True  #25 (line in Coconut source)
            if _coconut_match_check_0:  #25 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #25 (line in Coconut source)
                i = _coconut_match_set_name_i  #25 (line in Coconut source)
                if i < 0:  #25 (line in Coconut source)

                    raise IndexError("Prelude.!!: negative index")  #26 (line in Coconut source)
                else:  #25 (line in Coconut source)
                    _coconut_match_check_0 = False  #25 (line in Coconut source)

        if not _coconut_match_check_0:  #27 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #27 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #27 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #27 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_6  #27 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_7  #27 (line in Coconut source)
                if not _coconut_match_kwargs:  #27 (line in Coconut source)
                    _coconut_match_check_0 = True  #27 (line in Coconut source)
            if _coconut_match_check_0:  #27 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #27 (line in Coconut source)
                i = _coconut_match_set_name_i  #27 (line in Coconut source)

                return _coconut_iter_getitem(xs, i)  #27 (line in Coconut source)



        if _coconut_match_check_0 is False:  #15 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def index', _coconut_match_args, _coconut_match_kwargs)  #15 (line in Coconut source)




if TYPE_CHECKING:  #30 (line in Coconut source)
    _coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #30 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
    @_coconut.typing.overload  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def atMaybe(xs: T.Mapping[_coconut_typevar_K_0, _coconut_typevar_A_0], i: _coconut_typevar_K_0) -> Maybe[_coconut_typevar_A_0]:  #30 (line in Coconut source)
        """
    (!?) :: container -> index -> Maybe element
    atMaybe :: [a] -> Int -> Maybe a
    """  #30 (line in Coconut source)

        if (defines)(xs, "__atMaybe__"):  #38 (line in Coconut source)
            raise _coconut.NotImplementedError  #38 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_1):  #39 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Mapping[_coconut_typevar_K_0, _coconut_typevar_A_0], None)), _abc.Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))), _coconut.typing.cast(T.Mapping[_coconut_typevar_K_0, _coconut_typevar_A_0], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_0], None)), _abc.Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_0], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _abc.Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
            m = xs  #39 (line in Coconut source)
            k = i  #39 (line in Coconut source)
            return Just(m[k]) if k in m else nothing  #39 (line in Coconut source)
        if i < 0:  #40 (line in Coconut source)
            raise _coconut.NotImplementedError  #40 (line in Coconut source)
        raise _coconut.NotImplementedError  # type: ignore  #41 (line in Coconut source)
    @_coconut.typing.overload  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def atMaybe(xs: _coconut.typing.Iterable[_coconut_typevar_A_0], i: int) -> Maybe[_coconut_typevar_A_0]:  #30 (line in Coconut source)
        """
    (!?) :: container -> index -> Maybe element
    atMaybe :: [a] -> Int -> Maybe a
    """  #30 (line in Coconut source)

        if (defines)(xs, "__atMaybe__"):  #38 (line in Coconut source)
            raise _coconut.NotImplementedError  #38 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_2):  #39 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_0], None)), _abc.Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_0], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Mapping[_coconut_typevar_K_0, _coconut_typevar_A_0], None)), _abc.Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Mapping[_coconut_typevar_K_0, _coconut_typevar_A_0], None)), _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Mapping[_coconut_typevar_K_0, _coconut_typevar_A_0], None)), _abc.Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))), _coconut.typing.cast(T.Mapping[_coconut_typevar_K_0, _coconut_typevar_A_0], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _abc.Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
            m = xs  #39 (line in Coconut source)
            k = i  #39 (line in Coconut source)
            return Just(m[k]) if k in m else nothing  #39 (line in Coconut source)
        if i < 0:  #40 (line in Coconut source)
            raise _coconut.NotImplementedError  #40 (line in Coconut source)
        raise _coconut.NotImplementedError  # type: ignore  #41 (line in Coconut source)
    @_coconut.typing.overload  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def atMaybe(xs: T.Any, i: T.Any) -> Maybe[T.Any]:  #30 (line in Coconut source)
        """
    (!?) :: container -> index -> Maybe element
    atMaybe :: [a] -> Int -> Maybe a
    """  #30 (line in Coconut source)

        _coconut_case_xs_3 = xs  #38 (line in Coconut source)
        _coconut_case_i_2 = i  #38 (line in Coconut source)
        if (defines)(_coconut_case_xs_3, "__atMaybe__"):  #38 (line in Coconut source)
            raise _coconut.NotImplementedError  #38 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_3):  #39 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _abc.Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Mapping[_coconut_typevar_K_0, _coconut_typevar_A_0], None)), _abc.Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Mapping[_coconut_typevar_K_0, _coconut_typevar_A_0], None)), _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_0], None)), _abc.Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_0], None)), _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Mapping[_coconut_typevar_K_0, _coconut_typevar_A_0], None)), _abc.Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))), _coconut.typing.cast(T.Mapping[_coconut_typevar_K_0, _coconut_typevar_A_0], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_0], None)), _abc.Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_0], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
            m = _coconut_sentinel  #39 (line in Coconut source)
            k = i  #39 (line in Coconut source)
            return Just(m[k]) if k in m else nothing  #39 (line in Coconut source)
        _coconut_case_i_3 = i  #40 (line in Coconut source)
        if _coconut_case_i_3 < 0:  #40 (line in Coconut source)
            raise _coconut.NotImplementedError  #40 (line in Coconut source)
        raise _coconut.NotImplementedError  # type: ignore  #41 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def atMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)
        """
    (!?) :: container -> index -> Maybe element
    atMaybe :: [a] -> Int -> Maybe a
    """  #30 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    @_coconut_match_params(('0 xs, i', '0 m, k', '1 _coconut_match_arg_0, i'))  #30 (line in Coconut source)
    def atMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)
        """
    (!?) :: container -> index -> Maybe element
    atMaybe :: [a] -> Int -> Maybe a
    """  #30 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #30 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #30 (line in Coconut source)
        if not _coconut_match_check_1:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #38 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #38 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #38 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_9  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_1 = True  #38 (line in Coconut source)
            if _coconut_match_check_1:  #38 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #38 (line in Coconut source)
                i = _coconut_match_set_name_i  #38 (line in Coconut source)
                if (defines)(xs, "__atMaybe__"):  #38 (line in Coconut source)

                    return _coconut_tail_call_of(method(xs, "__atMaybe__"))(i)  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut_match_check_1 = False  #38 (line in Coconut source)

        if not _coconut_match_check_1:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #39 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #39 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_10, _abc.Mapping):  #39 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_10  #39 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_11  #39 (line in Coconut source)
                    if not _coconut_match_kwargs:  #39 (line in Coconut source)
                        _coconut_match_check_1 = True  #39 (line in Coconut source)
            if _coconut_match_check_1:  #39 (line in Coconut source)
                m = _coconut_match_set_name_m  #39 (line in Coconut source)
                k = _coconut_match_set_name_k  #39 (line in Coconut source)

                if k in m:  #39 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(m[k])  #39 (line in Coconut source)
                return nothing  #39 (line in Coconut source)

        if not _coconut_match_check_1:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #40 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_12  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_1 = True  #40 (line in Coconut source)
            if _coconut_match_check_1:  #40 (line in Coconut source)
                i = _coconut_match_set_name_i  #40 (line in Coconut source)
                if i < 0:  #40 (line in Coconut source)

                    return nothing  #40 (line in Coconut source)
                else:  #40 (line in Coconut source)
                    _coconut_match_check_1 = False  #40 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #41 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  # type: ignore  #41 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  # type: ignore  #41 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  # type: ignore  #41 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_13  # type: ignore  #41 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_14  # type: ignore  #41 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #41 (line in Coconut source)
                    _coconut_match_check_1 = True  # type: ignore  #41 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #41 (line in Coconut source)
                xs = _coconut_match_set_name_xs  # type: ignore  #41 (line in Coconut source)
                i = _coconut_match_set_name_i  # type: ignore  #41 (line in Coconut source)

                return (next)((map)(Just, _coconut_iter_getitem(xs, _coconut.slice(i, i + 1))), nothing)  # type: ignore  #41 (line in Coconut source)



        if _coconut_match_check_1 is False:  #30 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def atMaybe[K, A]', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)




__all__ = [  #44 (line in Coconut source)
    "index",  #45 (line in Coconut source)
    "atMaybe"]  #46 (line in Coconut source)
