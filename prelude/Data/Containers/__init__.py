#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf9997375

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Containers/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Containers: sets and maps of any kind, by the same functions (the
mono-traversable package). Maps are dicts, frozendicts, or other mappings, and
also lists of pairs, whose keys needn't be hashable and keep their order; sets
are frozensets, sets, or other ones.

    insertMap("b", 2, [("a", 1)]) == [("b", 2), ("a", 1)]
    insertMap("b", 2, {"a": 1}) == frozendict(a=1, b=2)
    unionWith((+), {"a": 1}, {"a": 2, "b": 3}) == frozendict(a=3, b=3)

Where Haskell knows from the context what to make, the type is the first
argument: mapFromList(dict, pairs), singletonSet(frozenset, x).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



from collections.abc import Mapping as _Mapping  #15 (line in Coconut source)
from collections.abc import Set as _Set  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.classes import rebuild  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
import prelude.Data.List as _L  #20 (line in Coconut source)

from prelude.Data.Maybe import fromMaybe  #22 (line in Coconut source)
from prelude.Data.MonoTraversable import _like  #23 (line in Coconut source)
from prelude.Data.MonoTraversable import otoList  #23 (line in Coconut source)
from prelude.typevars import TypeForm  #24 (line in Coconut source)
from prelude.util import type_parts  #25 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def _again(like: T.Any, pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #28 (line in Coconut source)
    """A map like another one from pairs, whose keys are all different."""  #29 (line in Coconut source)
    if (_coconut.isinstance)(like, (dict, frozendict)):  #31 (line in Coconut source)
        return _coconut_tail_call_of(frozendict)(pairs)  #31 (line in Coconut source)
    if (isinstance)(like, _Mapping):  #32 (line in Coconut source)
        return _coconut_tail_call_of(rebuild)(like, pairs)  #32 (line in Coconut source)
    return [*pairs,]  #32 (line in Coconut source)


# What sets and maps have in common:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_again)  #28 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    def member(k: T.Any, xs: T.Any) -> bool:  #40 (line in Coconut source)
        """
    member :: SetContainer set => ContainerKey set -> set -> Bool
    """  #40 (line in Coconut source)

        _coconut_case_item_0 = xs  #45 (line in Coconut source)
        if _coconut.bool():  #45 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_sentinel  #45 (line in Coconut source)
            return k in _coconut_case_xs_0  #45 (line in Coconut source)
        pairs = _coconut_sentinel  #46 (line in Coconut source)
        return k in map(_coconut.operator.itemgetter((0)), pairs)  #46 (line in Coconut source)


else:  #40 (line in Coconut source)
    @_coconut_match_params('0 k, xs', {"k": 'T.Any', "xs": 'T.Any', "return": 'bool'})  #40 (line in Coconut source)
    def member(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
        """
    member :: SetContainer set => ContainerKey set -> set -> Bool
    """  #40 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #40 (line in Coconut source)
        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #45 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #45 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_0  #45 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, (_Mapping, _Set)):  #45 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                k = _coconut_match_set_name_k  #45 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #45 (line in Coconut source)

                return k in xs  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #46 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("pairs" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #46 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pairs")  #46 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_2  #46 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_match_temp_3  #46 (line in Coconut source)
                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                    _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                k = _coconut_match_set_name_k  #46 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #46 (line in Coconut source)

                return k in map(_coconut.operator.itemgetter((0)), pairs)  #46 (line in Coconut source)



        if _coconut_match_check_0 is False:  #40 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def member', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)




def notMember(k: T.Any, xs: T.Any) -> bool:  #49 (line in Coconut source)
    """
    notMember :: SetContainer set => ContainerKey set -> set -> Bool
    """  #52 (line in Coconut source)
    return not member(k, xs)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #49 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def union(xs: T.Any, ys: T.Any) -> T.Any:  #56 (line in Coconut source)
        """
    union :: SetContainer set => set -> set -> set
    -- with the values of the first, where both have some
    """  #56 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #62 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  #62 (line in Coconut source)
            _coconut_case_xs_1 = xs  #62 (line in Coconut source)
            return _coconut_case_xs_1 | ys  #62 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #63 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_1):  #63 (line in Coconut source)
            _coconut_case_xs_2 = xs  #63 (line in Coconut source)
            return _again(  #63 (line in Coconut source)
                _coconut_case_xs_2, [*_coconut_case_xs_2.items(), *((k, v) for k, v in ys.items() if k not in _coconut_case_xs_2)])  #64 (line in Coconut source)
        return (list)(_L.unionBy(lambda x, y: x[0] == y[0], xs, ys))  #66 (line in Coconut source)


else:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    @_coconut_match_params('0 xs, ys', {"xs": 'T.Any', "ys": 'T.Any', "return": 'T.Any'})  #56 (line in Coconut source)
    def union(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
        """
    union :: SetContainer set => set -> set -> set
    -- with the values of the first, where both have some
    """  #56 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #56 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #56 (line in Coconut source)
        if not _coconut_match_check_1:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #62 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #62 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, _Set):  #62 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_4  #62 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_5  #62 (line in Coconut source)
                    if not _coconut_match_kwargs:  #62 (line in Coconut source)
                        _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #62 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #62 (line in Coconut source)

                return xs | ys  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #63 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #63 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, _Mapping):  #63 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_6  #63 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_7  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #63 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #63 (line in Coconut source)

                return _coconut_tail_call_of(_again)(  #63 (line in Coconut source)
                    xs, [*xs.items(), *((k, v) for k, v in ys.items() if k not in xs)])  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #66 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #66 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #66 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_9  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_match_check_1:  #66 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #66 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #66 (line in Coconut source)

                return (list)(_L.unionBy(lambda x, y: x[0] == y[0], xs, ys))  #66 (line in Coconut source)



        if _coconut_match_check_1 is False:  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def union', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)




_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def unions(tp: TypeForm[_coconut_typevar_M_0], xss: T.Any) -> _coconut_typevar_M_0:  #69 (line in Coconut source)
    """
    unions :: (SetContainer set, MonoFoldable mono, Element mono ~ set) => mono -> set
    -- sets or maps of the type tp, which is what comes of none
    """  #73 (line in Coconut source)
    _coconut_where_found_0 = otoList(xss)  #75 (line in Coconut source)


    if _coconut_where_found_0:  #74 (line in Coconut source)
        return reduce(union, _coconut_where_found_0)  #74 (line in Coconut source)
    return _coconut_tail_call_of(_empty)(tp)  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #69 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _empty(tp: T.Any) -> T.Any:  #78 (line in Coconut source)
    _coconut_where_origin_0 = type_parts(tp)[0]  #82 (line in Coconut source)


    if _coconut_where_origin_0 is _Mapping or (_coconut.issubclass)(_coconut_where_origin_0, (dict, frozendict)):  #79 (line in Coconut source)
        return _coconut_tail_call_of(frozendict)()  #79 (line in Coconut source)
    return _coconut_tail_call_of(_like)(_coconut_where_origin_0, [])  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_empty)  #78 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def difference(xs: T.Any, ys: T.Any) -> T.Any:  #85 (line in Coconut source)
        """
    difference :: SetContainer set => set -> set -> set
    """  #85 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #90 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_2):  #90 (line in Coconut source)
            _coconut_case_xs_3 = xs  #90 (line in Coconut source)
            return _coconut_case_xs_3 - ys  #90 (line in Coconut source)
        return _again(xs, ((k, v) for k, v in mapToList(xs) if notMember(k, ys)))  #91 (line in Coconut source)


else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_match_params('0 xs, ys', {"xs": 'T.Any', "ys": 'T.Any', "return": 'T.Any'})  #85 (line in Coconut source)
    def difference(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """
    difference :: SetContainer set => set -> set -> set
    """  #85 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #85 (line in Coconut source)
        if not _coconut_match_check_2:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #90 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #90 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_10, _Set):  #90 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_10  #90 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_11  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_2 = True  #90 (line in Coconut source)
            if _coconut_match_check_2:  #90 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #90 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #90 (line in Coconut source)

                return xs - ys  #90 (line in Coconut source)

        if not _coconut_match_check_2:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #91 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #91 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_12  #91 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_13  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_2 = True  #91 (line in Coconut source)
            if _coconut_match_check_2:  #91 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #91 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #91 (line in Coconut source)

                return _coconut_tail_call_of(_again)(xs, ((k, v) for k, v in mapToList(xs) if notMember(k, ys)))  #91 (line in Coconut source)



        if _coconut_match_check_2 is False:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def difference', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)




if TYPE_CHECKING:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def intersection(xs: T.Any, ys: T.Any) -> T.Any:  #94 (line in Coconut source)
        """
    intersection :: SetContainer set => set -> set -> set
    """  #94 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #99 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_3):  #99 (line in Coconut source)
            _coconut_case_xs_4 = xs  #99 (line in Coconut source)
            return _coconut_case_xs_4 & ys  #99 (line in Coconut source)
        return _again(xs, ((k, v) for k, v in mapToList(xs) if member(k, ys)))  #100 (line in Coconut source)


else:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    @_coconut_match_params('0 xs, ys', {"xs": 'T.Any', "ys": 'T.Any', "return": 'T.Any'})  #94 (line in Coconut source)
    def intersection(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """
    intersection :: SetContainer set => set -> set -> set
    """  #94 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #94 (line in Coconut source)
        if not _coconut_match_check_3:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #99 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #99 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, _Set):  #99 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_14  #99 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_15  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_3 = True  #99 (line in Coconut source)
            if _coconut_match_check_3:  #99 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #99 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #99 (line in Coconut source)

                return xs & ys  #99 (line in Coconut source)

        if not _coconut_match_check_3:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #100 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #100 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_16  #100 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_17  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_3 = True  #100 (line in Coconut source)
            if _coconut_match_check_3:  #100 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #100 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #100 (line in Coconut source)

                return _coconut_tail_call_of(_again)(xs, ((k, v) for k, v in mapToList(xs) if member(k, ys)))  #100 (line in Coconut source)



        if _coconut_match_check_3 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def intersection', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def keys(xs: T.Any) -> T.List[T.Any]:  #103 (line in Coconut source)
        """
    keys :: SetContainer set => set -> [ContainerKey set]
    """  #103 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #108 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_4):  #108 (line in Coconut source)
            _coconut_case_xs_5 = xs  #108 (line in Coconut source)
            return setToList(_coconut_case_xs_5)  #108 (line in Coconut source)
        return [k for k, _ in mapToList(xs)]  #109 (line in Coconut source)


# Maps:


else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": 'T.Any', "return": 'T.List[T.Any]'})  #103 (line in Coconut source)
    def keys(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """
    keys :: SetContainer set => set -> [ContainerKey set]
    """  #103 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #103 (line in Coconut source)
        if not _coconut_match_check_4:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #108 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, _Set):  #108 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_18  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_4 = True  #108 (line in Coconut source)
            if _coconut_match_check_4:  #108 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #108 (line in Coconut source)

                return _coconut_tail_call_of(setToList)(xs)  #108 (line in Coconut source)

        if not _coconut_match_check_4:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #109 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_19  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_4 = True  #109 (line in Coconut source)
            if _coconut_match_check_4:  #109 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #109 (line in Coconut source)

                return [k for k, _ in mapToList(xs)]  #109 (line in Coconut source)






        if _coconut_match_check_4 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def keys', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




if TYPE_CHECKING:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def lookup(k: T.Any, m: T.Any) -> Maybe[T.Any]:  #115 (line in Coconut source)
        """
    lookup :: IsMap map => ContainerKey map -> map -> Maybe (MapValue map)
    """  #115 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #120 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_5):  #120 (line in Coconut source)
            _coconut_case_m_0 = m  #120 (line in Coconut source)
            return Just(_coconut_case_m_0[k]) if k in _coconut_case_m_0 else nothing  #120 (line in Coconut source)
        pairs = m  #121 (line in Coconut source)
        return _L.lookup(k, pairs)  #121 (line in Coconut source)


else:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    @_coconut_match_params('0 k, m', {"k": 'T.Any', "m": 'T.Any', "return": 'Maybe[T.Any]'})  #115 (line in Coconut source)
    def lookup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
        """
    lookup :: IsMap map => ContainerKey map -> map -> Maybe (MapValue map)
    """  #115 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #115 (line in Coconut source)
        if not _coconut_match_check_5:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #120 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #120 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_20  #120 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_21, _Mapping):  #120 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_21  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_5 = True  #120 (line in Coconut source)
            if _coconut_match_check_5:  #120 (line in Coconut source)
                k = _coconut_match_set_name_k  #120 (line in Coconut source)
                m = _coconut_match_set_name_m  #120 (line in Coconut source)

                if k in m:  #120 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(m[k])  #120 (line in Coconut source)
                return nothing  #120 (line in Coconut source)

        if not _coconut_match_check_5:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("pairs" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #121 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pairs")  #121 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_22  #121 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_match_temp_23  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_5 = True  #121 (line in Coconut source)
            if _coconut_match_check_5:  #121 (line in Coconut source)
                k = _coconut_match_set_name_k  #121 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #121 (line in Coconut source)

                return _coconut_tail_call_of(_L.lookup)(k, pairs)  #121 (line in Coconut source)



        if _coconut_match_check_5 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\lookup', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)




if TYPE_CHECKING:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def insertMap(k: T.Any, v: T.Any, m: T.Any) -> T.Any:  #124 (line in Coconut source)
        """
    insertMap :: IsMap map => ContainerKey map -> MapValue map -> map -> map
    """  #124 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #129 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_6):  #129 (line in Coconut source)
            _coconut_case_m_1 = m  #129 (line in Coconut source)
            return _again(_coconut_case_m_1, {**_coconut_case_m_1, k: v}.items())  #129 (line in Coconut source)
        pairs = m  #130 (line in Coconut source)
        return [(k, v), *deleteMap(k, pairs)]  #130 (line in Coconut source)


else:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    @_coconut_match_params('0 k, v, m', {"k": 'T.Any', "v": 'T.Any', "m": 'T.Any', "return": 'T.Any'})  #124 (line in Coconut source)
    def insertMap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)
        """
    insertMap :: IsMap map => ContainerKey map -> MapValue map -> map -> map
    """  #124 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #124 (line in Coconut source)
        if not _coconut_match_check_6:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #129 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #129 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #129 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_24  #129 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_25  #129 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_26, _Mapping):  #129 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_26  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_6 = True  #129 (line in Coconut source)
            if _coconut_match_check_6:  #129 (line in Coconut source)
                k = _coconut_match_set_name_k  #129 (line in Coconut source)
                v = _coconut_match_set_name_v  #129 (line in Coconut source)
                m = _coconut_match_set_name_m  #129 (line in Coconut source)

                return _coconut_tail_call_of(_again)(m, {**m, k: v}.items())  #129 (line in Coconut source)

        if not _coconut_match_check_6:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("pairs" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #130 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #130 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("pairs")  #130 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_27  #130 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_28  #130 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_match_temp_29  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_6 = True  #130 (line in Coconut source)
            if _coconut_match_check_6:  #130 (line in Coconut source)
                k = _coconut_match_set_name_k  #130 (line in Coconut source)
                v = _coconut_match_set_name_v  #130 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #130 (line in Coconut source)

                return [(k, v), *deleteMap(k, pairs)]  #130 (line in Coconut source)



        if _coconut_match_check_6 is False:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def insertMap', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)




if TYPE_CHECKING:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def deleteMap(k: T.Any, m: T.Any) -> T.Any:  #133 (line in Coconut source)
        """
    deleteMap :: IsMap map => ContainerKey map -> map -> map
    """  #133 (line in Coconut source)

        return _again(m, (pair for pair in mapToList(m) if pair[0] != k))  #138 (line in Coconut source)


else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('0 k, m', {"k": 'T.Any', "m": 'T.Any', "return": 'T.Any'})  #133 (line in Coconut source)
    def deleteMap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        """
    deleteMap :: IsMap map => ContainerKey map -> map -> map
    """  #133 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        if not _coconut_match_check_7:  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #138 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #138 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_30  #138 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_31  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_7 = True  #138 (line in Coconut source)
            if _coconut_match_check_7:  #138 (line in Coconut source)
                k = _coconut_match_set_name_k  #138 (line in Coconut source)
                m = _coconut_match_set_name_m  #138 (line in Coconut source)

                return _coconut_tail_call_of(_again)(m, (pair for pair in mapToList(m) if pair[0] != k))  #138 (line in Coconut source)



        if _coconut_match_check_7 is False:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def deleteMap', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)




_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def singletonMap(tp: TypeForm[_coconut_typevar_M_1], k: T.Any, v: T.Any) -> _coconut_typevar_M_1:  #141 (line in Coconut source)
    """
    singletonMap :: IsMap map => ContainerKey map -> MapValue map -> map
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(mapFromList)(tp, [(k, v),])  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singletonMap)  #141 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #148 (line in Coconut source)

def mapFromList(tp: TypeForm[_coconut_typevar_M_2], pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> _coconut_typevar_M_2:  #148 (line in Coconut source)
    """
    mapFromList :: IsMap map => [(ContainerKey map, MapValue map)] -> map
    """  #151 (line in Coconut source)
    return T.cast(T.Any, _again(_empty(tp), pairs))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapFromList)  #148 (line in Coconut source)


if TYPE_CHECKING:  #155 (line in Coconut source)
    def mapToList(m: T.Any) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #155 (line in Coconut source)
        """
    mapToList :: IsMap map => map -> [(ContainerKey map, MapValue map)]
    """  #155 (line in Coconut source)

        _coconut_case_instance_7 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #160 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_7):  #160 (line in Coconut source)
            _coconut_case_m_2 = m  #160 (line in Coconut source)
            return [*_coconut_case_m_2.items(),]  #160 (line in Coconut source)
        pairs = m  #161 (line in Coconut source)
        return [*pairs,]  #161 (line in Coconut source)


else:  #155 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'T.List[(_coconut.typing.Tuple[T.Any, T.Any])]'})  #155 (line in Coconut source)
    def mapToList(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        """
    mapToList :: IsMap map => map -> [(ContainerKey map, MapValue map)]
    """  #155 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #155 (line in Coconut source)
        if not _coconut_match_check_8:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #160 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, _Mapping):  #160 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_32  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_8 = True  #160 (line in Coconut source)
            if _coconut_match_check_8:  #160 (line in Coconut source)
                m = _coconut_match_set_name_m  #160 (line in Coconut source)

                return [*m.items(),]  #160 (line in Coconut source)

        if not _coconut_match_check_8:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pairs" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pairs")  #161 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_match_temp_33  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_8 = True  #161 (line in Coconut source)
            if _coconut_match_check_8:  #161 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #161 (line in Coconut source)

                return [*pairs,]  #161 (line in Coconut source)



        if _coconut_match_check_8 is False:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapToList', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)




@_coconut_tco  #164 (line in Coconut source)
def findWithDefault(default: T.Any, k: T.Any, m: T.Any) -> T.Any:  #164 (line in Coconut source)
    """
    findWithDefault :: IsMap map => MapValue map -> ContainerKey map -> map -> MapValue map
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(default, lookup(k, m))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findWithDefault)  #164 (line in Coconut source)


_coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def insertWith(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], k: T.Any, v: T.Any, m: _coconut_typevar_M_3) -> _coconut_typevar_M_3:  #171 (line in Coconut source)
    """
    insertWith :: IsMap map => (MapValue map -> MapValue map -> MapValue map) -> ContainerKey map -> MapValue map -> map -> map
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(insertWithKey)(lambda _, new, old: func(new, old), k, v, m)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWith)  #171 (line in Coconut source)


_coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #178 (line in Coconut source)

def insertWithKey(  #178 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #179 (line in Coconut source)
    k: T.Any,  #180 (line in Coconut source)
    v: T.Any,  #181 (line in Coconut source)
    m: _coconut_typevar_M_4) -> _coconut_typevar_M_4:  #182 (line in Coconut source)
    """
    insertWithKey :: IsMap map => (ContainerKey map -> MapValue map -> MapValue map -> MapValue map) -> ContainerKey map -> MapValue map -> map -> map
    """  #186 (line in Coconut source)
    return insertLookupWithKey(func, k, v, m)[1]  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWithKey)  #178 (line in Coconut source)


_coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #190 (line in Coconut source)

def insertLookupWithKey(  #190 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #191 (line in Coconut source)
    k: T.Any,  #192 (line in Coconut source)
    v: T.Any,  #193 (line in Coconut source)
    m: _coconut_typevar_M_5) -> (  #194 (line in Coconut source)
    _coconut.typing.Tuple[Maybe[T.Any], _coconut_typevar_M_5]):  #195 (line in Coconut source)
    """
    insertLookupWithKey :: IsMap map => (ContainerKey map -> MapValue map -> MapValue map -> MapValue map) -> ContainerKey map -> MapValue map -> map -> (Maybe (MapValue map), map)
    """  #198 (line in Coconut source)
    _coconut_where_old_0 = lookup(k, m)  #200 (line in Coconut source)


    return (_coconut_where_old_0, insertMap(k, func(k, v, _coconut_where_old_0.x) if (isinstance)(_coconut_where_old_0, Just) else v, m))  #199 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertLookupWithKey)  #190 (line in Coconut source)


_coconut_typevar_M_6 = _coconut.typing.TypeVar("_coconut_typevar_M_6", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #206 (line in Coconut source)
def adjustMap(func: _coconut.typing.Callable[[T.Any], T.Any], k: T.Any, m: _coconut_typevar_M_6) -> _coconut_typevar_M_6:  #203 (line in Coconut source)
    """
    adjustMap :: IsMap map => (MapValue map -> MapValue map) -> ContainerKey map -> map -> map
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(adjustWithKey)(lambda _, v: func(v), k, m)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustMap)  #203 (line in Coconut source)


_coconut_typevar_M_7 = _coconut.typing.TypeVar("_coconut_typevar_M_7", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def adjustWithKey(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], k: T.Any, m: _coconut_typevar_M_7) -> _coconut_typevar_M_7:  #210 (line in Coconut source)
    """
    adjustWithKey :: IsMap map => (ContainerKey map -> MapValue map -> MapValue map) -> ContainerKey map -> map -> map
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(updateWithKey)(lambda key, v: Just(func(key, v)), k, m)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustWithKey)  #210 (line in Coconut source)


_coconut_typevar_M_8 = _coconut.typing.TypeVar("_coconut_typevar_M_8", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #220 (line in Coconut source)
def updateMap(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], k: T.Any, m: _coconut_typevar_M_8) -> _coconut_typevar_M_8:  #217 (line in Coconut source)
    """
    updateMap :: IsMap map => (MapValue map -> Maybe (MapValue map)) -> ContainerKey map -> map -> map
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(updateWithKey)(lambda _, v: func(v), k, m)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMap)  #217 (line in Coconut source)


_coconut_typevar_M_9 = _coconut.typing.TypeVar("_coconut_typevar_M_9", infer_variance=True)  #224 (line in Coconut source)

def updateWithKey(func: _coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]], k: T.Any, m: _coconut_typevar_M_9) -> _coconut_typevar_M_9:  #224 (line in Coconut source)
    """
    updateWithKey :: IsMap map => (ContainerKey map -> MapValue map -> Maybe (MapValue map)) -> ContainerKey map -> map -> map
    """  #227 (line in Coconut source)
    return updateLookupWithKey(func, k, m)[1]  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWithKey)  #224 (line in Coconut source)


_coconut_typevar_M_10 = _coconut.typing.TypeVar("_coconut_typevar_M_10", infer_variance=True)  #231 (line in Coconut source)

def updateLookupWithKey(  #231 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]],  #232 (line in Coconut source)
    k: T.Any,  #233 (line in Coconut source)
    m: _coconut_typevar_M_10) -> (  #234 (line in Coconut source)
    _coconut.typing.Tuple[Maybe[T.Any], _coconut_typevar_M_10]):  #235 (line in Coconut source)
    """
    updateLookupWithKey :: IsMap map => (ContainerKey map -> MapValue map -> Maybe (MapValue map)) -> ContainerKey map -> map -> (Maybe (MapValue map), map)
    -- the new value, or the old one if it's deleted, and the map
    """  #239 (line in Coconut source)
    _coconut_case_match_to_0 = lookup(k, m)  #240 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #241 (line in Coconut source)
    if TYPE_CHECKING:  #241 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #241 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #241 (line in Coconut source)
        _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        if _coconut_match_temp_34 is not None:  #241 (line in Coconut source)
            _coconut_case_match_check_0 = True  #241 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #241 (line in Coconut source)
        return nothing, m  #242 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #243 (line in Coconut source)
        if TYPE_CHECKING:  #243 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #243 (line in Coconut source)
            _coconut_match_set_name_old = _coconut.unmatched  #243 (line in Coconut source)
            old = _coconut.unmatched  #243 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #243 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #243 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #243 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_temp_35[0]  #243 (line in Coconut source)
                _coconut_case_match_check_0 = True  #243 (line in Coconut source)
        if _coconut_case_match_check_0:  #243 (line in Coconut source)
            old = _coconut_match_set_name_old  #243 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #243 (line in Coconut source)
            _coconut_case_match_to_1 = func(k, old)  #244 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #245 (line in Coconut source)
            if TYPE_CHECKING:  #245 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #245 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #245 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                if _coconut_match_temp_36 is not None:  #245 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #245 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #245 (line in Coconut source)
                return Just(old), deleteMap(k, m)  #246 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #247 (line in Coconut source)
                if TYPE_CHECKING:  #247 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #247 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut.unmatched  #247 (line in Coconut source)
                    new = _coconut.unmatched  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #247 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #247 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut_match_temp_37[0]  #247 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #247 (line in Coconut source)
                if _coconut_case_match_check_1:  #247 (line in Coconut source)
                    new = _coconut_match_set_name_new  #247 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #247 (line in Coconut source)
                    return Just(new), insertMap(k, new, m)  #248 (line in Coconut source)


            if _coconut_case_match_check_1 is False:  #244 (line in Coconut source)
                if TYPE_CHECKING:  #244 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #244 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #244 (line in Coconut source)
                        _coconut.match_already_handled()  #244 (line in Coconut source)
                    else:  #244 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #244 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #244 (line in Coconut source)

        else:  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #240 (line in Coconut source)
                    _coconut.match_already_handled()  #240 (line in Coconut source)
                else:  #240 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #240 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateLookupWithKey)  #231 (line in Coconut source)


_coconut_typevar_M_11 = _coconut.typing.TypeVar("_coconut_typevar_M_11", infer_variance=True)  #251 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def alterMap(func: _coconut.typing.Callable[[Maybe[T.Any]], Maybe[T.Any]], k: T.Any, m: _coconut_typevar_M_11) -> _coconut_typevar_M_11:  #251 (line in Coconut source)
    """
    alterMap :: IsMap map => (Maybe (MapValue map) -> Maybe (MapValue map)) -> ContainerKey map -> map -> map
    """  #254 (line in Coconut source)
    _coconut_case_match_to_2 = func(lookup(k, m))  #255 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #256 (line in Coconut source)
    if TYPE_CHECKING:  #256 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #256 (line in Coconut source)
        _coconut_match_set_name_new = _coconut.unmatched  #256 (line in Coconut source)
        new = _coconut.unmatched  #256 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #256 (line in Coconut source)
        _coconut_match_temp_38 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
        if _coconut_match_temp_38 is not None:  #256 (line in Coconut source)
            _coconut_match_set_name_new = _coconut_match_temp_38[0]  #256 (line in Coconut source)
            _coconut_case_match_check_2 = True  #256 (line in Coconut source)
    if _coconut_case_match_check_2:  #256 (line in Coconut source)
        new = _coconut_match_set_name_new  #256 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #256 (line in Coconut source)
        return _coconut_tail_call_of(insertMap)(k, new, m)  #257 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #258 (line in Coconut source)
        if TYPE_CHECKING:  #258 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #258 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #258 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #258 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #258 (line in Coconut source)
                _coconut_case_match_check_2 = True  #258 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #258 (line in Coconut source)
            if member(k, m):  #259 (line in Coconut source)
                return _coconut_tail_call_of(deleteMap)(k, m)  #259 (line in Coconut source)
            return m  #259 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #255 (line in Coconut source)
        if TYPE_CHECKING:  #255 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #255 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #255 (line in Coconut source)
                _coconut.match_already_handled()  #255 (line in Coconut source)
            else:  #255 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #255 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #255 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterMap)  #251 (line in Coconut source)


_coconut_typevar_M_12 = _coconut.typing.TypeVar("_coconut_typevar_M_12", infer_variance=True)  #262 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def unionWith(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], m1: _coconut_typevar_M_12, m2: _coconut_typevar_M_12) -> _coconut_typevar_M_12:  #262 (line in Coconut source)
    """
    unionWith :: IsMap map => (MapValue map -> MapValue map -> MapValue map) -> map -> map -> map
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(unionWithKey)(lambda _, x, y: func(x, y), m1, m2)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #262 (line in Coconut source)


_coconut_typevar_M_13 = _coconut.typing.TypeVar("_coconut_typevar_M_13", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def unionWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], m1: _coconut_typevar_M_13, m2: _coconut_typevar_M_13) -> _coconut_typevar_M_13:  #269 (line in Coconut source)
    """
    unionWithKey :: IsMap map => (ContainerKey map -> MapValue map -> MapValue map -> MapValue map) -> map -> map -> map
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(_again)(m1, [*(  #273 (line in Coconut source)
            (k, func(k, v, other.x) if (isinstance)(other, Just) else v)  #275 (line in Coconut source)
            for k, v in mapToList(m1) for other in [lookup(k, m2),]),  #276 (line in Coconut source)
        *((k, v) for k, v in mapToList(m2) if notMember(k, m1))])  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWithKey)  #269 (line in Coconut source)


_coconut_typevar_M_14 = _coconut.typing.TypeVar("_coconut_typevar_M_14", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def unionsWith(tp: TypeForm[_coconut_typevar_M_14], func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], ms: _coconut.typing.Iterable[_coconut_typevar_M_14]) -> _coconut_typevar_M_14:  #282 (line in Coconut source)
    """
    unionsWith :: IsMap map => (MapValue map -> MapValue map -> MapValue map) -> [map] -> map
    -- maps of the type tp, which is what comes of none
    """  #286 (line in Coconut source)
    _coconut_where_found_1 = [*ms,]  #288 (line in Coconut source)


    if _coconut_where_found_1:  #287 (line in Coconut source)
        return reduce(_coconut_partial(unionWith, func), _coconut_where_found_1)  #287 (line in Coconut source)
    return _coconut_tail_call_of(_empty)(tp)  #287 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionsWith)  #282 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def mapWithKey(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], m: T.Any) -> T.Any:  #291 (line in Coconut source)
    """
    mapWithKey :: IsMap map => (ContainerKey map -> MapValue map -> MapValue map) -> map -> map
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(_again)(m, ((k, func(k, v)) for k, v in mapToList(m)))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithKey)  #291 (line in Coconut source)


_coconut_typevar_M_15 = _coconut.typing.TypeVar("_coconut_typevar_M_15", infer_variance=True)  #298 (line in Coconut source)

def omapKeysWith(  #298 (line in Coconut source)
    join: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #299 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #300 (line in Coconut source)
    m: _coconut_typevar_M_15) -> _coconut_typevar_M_15:  #301 (line in Coconut source)
    """
    omapKeysWith :: IsMap map => (MapValue map -> MapValue map -> MapValue map) -> (ContainerKey map -> ContainerKey map) -> map -> map
    -- join puts the values of keys that become the same together
    """  #306 (line in Coconut source)
    return reduce(  #307 (line in Coconut source)
        lambda acc, pair: unionWith(join, acc, _again(m, [(func(pair[0]), pair[1]),])),  #308 (line in Coconut source)
        mapToList(m),  #309 (line in Coconut source)
        _again(m, []))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omapKeysWith)  #298 (line in Coconut source)


mapKeysWith = omapKeysWith  #314 (line in Coconut source)


_coconut_typevar_M_16 = _coconut.typing.TypeVar("_coconut_typevar_M_16", infer_variance=True)  #317 (line in Coconut source)

@_coconut_tco  #320 (line in Coconut source)
def filterMap(pred: _coconut.typing.Callable[[T.Any], bool], m: _coconut_typevar_M_16) -> _coconut_typevar_M_16:  #317 (line in Coconut source)
    """
    filterMap :: IsMap map => (MapValue map -> Bool) -> map -> map
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(filterWithKey)(lambda _, v: pred(v), m)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterMap)  #317 (line in Coconut source)


_coconut_typevar_M_17 = _coconut.typing.TypeVar("_coconut_typevar_M_17", infer_variance=True)  #324 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def filterWithKey(pred: _coconut.typing.Callable[[T.Any, T.Any], bool], m: _coconut_typevar_M_17) -> _coconut_typevar_M_17:  #324 (line in Coconut source)
    """
    filterWithKey :: IsMap map => (ContainerKey map -> MapValue map -> Bool) -> map -> map
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(_again)(m, ((k, v) for k, v in mapToList(m) if pred(k, v)))  #328 (line in Coconut source)


# Two maps whose values have different types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterWithKey)  #324 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def differenceMap(m1: T.Any, m2: T.Any) -> T.Any:  #334 (line in Coconut source)
    """
    differenceMap :: PolyMap map => map value1 -> map value2 -> map value1
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(difference)(m1, m2)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceMap)  #334 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def differenceWithMap(  #341 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]],  #342 (line in Coconut source)
    m1: T.Any,  #343 (line in Coconut source)
    m2: T.Any  #344 (line in Coconut source)
    ) -> T.Any:  #345 (line in Coconut source)
    """
    differenceWithMap :: PolyMap map => (value1 -> value2 -> Maybe value1) -> map value1 -> map value2 -> map value1
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(_again)(m1, (  #349 (line in Coconut source)
        (k, kept.x)  #350 (line in Coconut source)
        for k, v in mapToList(m1)  #351 (line in Coconut source)
        for other in [lookup(k, m2),]  #352 (line in Coconut source)
        for kept in [func(v, other.x) if (isinstance)(other, Just) else Just(v),] if  #353 (line in Coconut source)
        (isinstance)(kept, Just)))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceWithMap)  #341 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def intersectionMap(m1: T.Any, m2: T.Any) -> T.Any:  #358 (line in Coconut source)
    """
    intersectionMap :: PolyMap map => map value1 -> map value2 -> map value1
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(intersection)(m1, m2)  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionMap)  #358 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def intersectionWithMap(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], m1: T.Any, m2: T.Any) -> T.Any:  #365 (line in Coconut source)
    """
    intersectionWithMap :: PolyMap map => (value1 -> value2 -> value3) -> map value1 -> map value2 -> map value3
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(_again)(m1, (  #369 (line in Coconut source)
        (k, func(v, other.x))  #370 (line in Coconut source)
        for k, v in mapToList(m1)  #371 (line in Coconut source)
        for other in [lookup(k, m2),] if  #372 (line in Coconut source)
        (isinstance)(other, Just)))  #373 (line in Coconut source)


# Sets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWithMap)  #365 (line in Coconut source)


_coconut_typevar_M_18 = _coconut.typing.TypeVar("_coconut_typevar_M_18", infer_variance=True)  #380 (line in Coconut source)

def insertSet(x: T.Any, xs: _coconut_typevar_M_18) -> _coconut_typevar_M_18:  #380 (line in Coconut source)
    """
    insertSet :: IsSet set => Element set -> set -> set
    """  #383 (line in Coconut source)
    return T.cast(T.Any, xs) | frozenset([x,])  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertSet)  #380 (line in Coconut source)


_coconut_typevar_M_19 = _coconut.typing.TypeVar("_coconut_typevar_M_19", infer_variance=True)  #387 (line in Coconut source)

def deleteSet(x: T.Any, xs: _coconut_typevar_M_19) -> _coconut_typevar_M_19:  #387 (line in Coconut source)
    """
    deleteSet :: IsSet set => Element set -> set -> set
    """  #390 (line in Coconut source)
    return T.cast(T.Any, xs) - frozenset([x,])  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteSet)  #387 (line in Coconut source)


_coconut_typevar_M_20 = _coconut.typing.TypeVar("_coconut_typevar_M_20", infer_variance=True)  #394 (line in Coconut source)

@_coconut_tco  #397 (line in Coconut source)
def singletonSet(tp: TypeForm[_coconut_typevar_M_20], x: T.Any) -> _coconut_typevar_M_20:  #394 (line in Coconut source)
    """
    singletonSet :: IsSet set => Element set -> set
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(setFromList)(tp, [x,])  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singletonSet)  #394 (line in Coconut source)


_coconut_typevar_M_21 = _coconut.typing.TypeVar("_coconut_typevar_M_21", infer_variance=True)  #401 (line in Coconut source)

@_coconut_tco  #404 (line in Coconut source)
def setFromList(tp: TypeForm[_coconut_typevar_M_21], xs: _coconut.typing.Iterable[T.Any]) -> _coconut_typevar_M_21:  #401 (line in Coconut source)
    """
    setFromList :: IsSet set => [Element set] -> set
    """  #404 (line in Coconut source)
    return _coconut_tail_call_of(_like)(type_parts(tp)[0], xs)  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFromList)  #401 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def setToList(xs: T.Any) -> T.List[T.Any]:  #408 (line in Coconut source)
    """
    setToList :: IsSet set => set -> [Element set]
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(otoList)(xs)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setToList)  #408 (line in Coconut source)


_coconut_typevar_M_22 = _coconut.typing.TypeVar("_coconut_typevar_M_22", infer_variance=True)  #415 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def filterSet(pred: _coconut.typing.Callable[[T.Any], bool], xs: _coconut_typevar_M_22) -> _coconut_typevar_M_22:  #415 (line in Coconut source)
    """
    filterSet :: IsSet set => (Element set -> Bool) -> set -> set
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, filter(pred, otoList(xs)))  #419 (line in Coconut source)


# Zips of containers with one type of element:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterSet)  #415 (line in Coconut source)


_coconut_typevar_M_23 = _coconut.typing.TypeVar("_coconut_typevar_M_23", infer_variance=True)  #425 (line in Coconut source)

@_coconut_tco  #428 (line in Coconut source)
def ozipWith(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut_typevar_M_23, ys: _coconut_typevar_M_23) -> _coconut_typevar_M_23:  #425 (line in Coconut source)
    """
    ozipWith :: MonoZip mono => (Element mono -> Element mono -> Element mono) -> mono -> mono -> mono
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, map(func, otoList(xs), otoList(ys)))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ozipWith)  #425 (line in Coconut source)


def ozip(xs: T.Any, ys: T.Any) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #432 (line in Coconut source)
    """
    ozip :: MonoZip mono => mono -> mono -> [(Element mono, Element mono)]
    """  #435 (line in Coconut source)
    return [*zip(otoList(xs), otoList(ys)),]  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ozip)  #432 (line in Coconut source)


_coconut_typevar_M_24 = _coconut.typing.TypeVar("_coconut_typevar_M_24", infer_variance=True)  #439 (line in Coconut source)

def ounzip(tp: TypeForm[_coconut_typevar_M_24], pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> (_coconut.typing.Tuple[_coconut_typevar_M_24, _coconut_typevar_M_24]):  #439 (line in Coconut source)
    """
    ounzip :: MonoZip mono => [(Element mono, Element mono)] -> (mono, mono)
    """  #442 (line in Coconut source)
    _coconut_where_origin_1 = type_parts(tp)[0]  #444 (line in Coconut source)
    _coconut_where_found_2 = [*pairs,]  #445 (line in Coconut source)


    return _like(_coconut_where_origin_1, map(_coconut.operator.itemgetter((0)), _coconut_where_found_2)), _like(_coconut_where_origin_1, map(_coconut.operator.itemgetter((1)), _coconut_where_found_2))  #443 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ounzip)  #439 (line in Coconut source)


__all__ = [  #448 (line in Coconut source)
    "adjustMap",  #449 (line in Coconut source)
    "adjustWithKey",  #450 (line in Coconut source)
    "alterMap",  #451 (line in Coconut source)
    "deleteMap",  #452 (line in Coconut source)
    "deleteSet",  #453 (line in Coconut source)
    "difference",  #454 (line in Coconut source)
    "differenceMap",  #455 (line in Coconut source)
    "differenceWithMap",  #456 (line in Coconut source)
    "filterMap",  #457 (line in Coconut source)
    "filterSet",  #458 (line in Coconut source)
    "filterWithKey",  #459 (line in Coconut source)
    "findWithDefault",  #460 (line in Coconut source)
    "insertLookupWithKey",  #461 (line in Coconut source)
    "insertMap",  #462 (line in Coconut source)
    "insertSet",  #463 (line in Coconut source)
    "insertWith",  #464 (line in Coconut source)
    "insertWithKey",  #465 (line in Coconut source)
    "intersection",  #466 (line in Coconut source)
    "intersectionMap",  #467 (line in Coconut source)
    "intersectionWithMap",  #468 (line in Coconut source)
    "keys",  #469 (line in Coconut source)
    "lookup",  #470 (line in Coconut source)
    "mapFromList",  #471 (line in Coconut source)
    "mapKeysWith",  #472 (line in Coconut source)
    "mapToList",  #473 (line in Coconut source)
    "mapWithKey",  #474 (line in Coconut source)
    "member",  #475 (line in Coconut source)
    "notMember",  #476 (line in Coconut source)
    "omapKeysWith",  #477 (line in Coconut source)
    "ounzip",  #478 (line in Coconut source)
    "ozip",  #479 (line in Coconut source)
    "ozipWith",  #480 (line in Coconut source)
    "setFromList",  #481 (line in Coconut source)
    "setToList",  #482 (line in Coconut source)
    "singletonMap",  #483 (line in Coconut source)
    "singletonSet",  #484 (line in Coconut source)
    "union",  #485 (line in Coconut source)
    "unions",  #486 (line in Coconut source)
    "unionsWith",  #487 (line in Coconut source)
    "unionWith",  #488 (line in Coconut source)
    "unionWithKey",  #489 (line in Coconut source)
    "updateLookupWithKey",  #490 (line in Coconut source)
    "updateMap",  #491 (line in Coconut source)
    "updateWithKey"]  #492 (line in Coconut source)
