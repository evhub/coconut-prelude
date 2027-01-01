#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa3e6d585

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/base/wearing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What Data.Functor.Barbie and Data.Functor.Transformer share: finding the
functor that a record's fields wear, from their annotations, and changing it.

They differ in which of a type's parameters is the functor, the last one
(for the functions that start with b) or the one before it (for those that
start with t), which is what a Level says.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import functools as _functools  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import liftA2  #13 (line in Coconut source)
from prelude.base.classes import mappend  #13 (line in Coconut source)
from prelude.base.classes import mempty  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.foldable import sequenceA  #14 (line in Coconut source)
from prelude.base.foldable import traverse  #14 (line in Coconut source)
from prelude.base.instances import defines  #15 (line in Coconut source)
from prelude.base.instances import method  #15 (line in Coconut source)
from prelude.base.instances import noInstance  #15 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #16 (line in Coconut source)
from prelude.Data.Functor.Product import Pair  #17 (line in Coconut source)
from prelude.util import same_type  #18 (line in Coconut source)
from prelude.util import substitute  #18 (line in Coconut source)
from prelude.util import type_parts  #18 (line in Coconut source)
from prelude.util import unalias  #18 (line in Coconut source)


# Wear:

#: the built-in types of one argument, which don't say that they have a parameter
_BUILTIN: T.Tuple[T.Any, ...] = (list, set, frozenset, type)  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)


def _applied(func: T.Any, tp: T.Any) -> T.Any:  #27 (line in Coconut source)
    """A type that takes a type, given one: Maybe or Either[str, T.Any] with int is Maybe[int] or Either[str, int]."""  #28 (line in Coconut source)
    origin, args = type_parts(func)  #29 (line in Coconut source)
    arity = len(getattr(origin, "__parameters__", ()))  #30 (line in Coconut source)
    _coconut_case_match_to_0 = (args, arity)  #31 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #32 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #32 (line in Coconut source)
        if TYPE_CHECKING:  #32 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #32 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #32 (line in Coconut source)
            _coconut_match_temp_0 = _coconut.unmatched  #32 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #32 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0[0]  #32 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0[1]  #32 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 0):  #32 (line in Coconut source)
                _coconut_case_match_check_0 = True  #32 (line in Coconut source)
        if _coconut_case_match_check_0:  #32 (line in Coconut source)
            _coconut_case_match_check_0 = False  #32 (line in Coconut source)
            if not _coconut_case_match_check_0:  #32 (line in Coconut source)
                if _coconut_match_temp_0 == 0:  #32 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #32 (line in Coconut source)

            if not _coconut_case_match_check_0:  #32 (line in Coconut source)
                if _coconut_match_temp_0 == 1:  #32 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #32 (line in Coconut source)

        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #32 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((), 0 or 1)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #32 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #32 (line in Coconut source)
        if TYPE_CHECKING:  #32 (line in Coconut source)
            assert arity is not None  #32 (line in Coconut source)
        return func[tp] if arity or func in _BUILTIN else func  #33 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #34 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #34 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #34 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #34 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0[0]  #34 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0):  #34 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #34 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #34 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #34 (line in Coconut source)
            return func[(*(T.Any,) * (arity - 1), tp)]  #35 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #36 (line in Coconut source)
        return origin[(*args[:-1], tp)]  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #27 (line in Coconut source)


class Bare():  #40 (line in Coconut source)
    """
    data Bare
    -- what Wear[Bare, A] is A for
    """  #44 (line in Coconut source)


if T.TYPE_CHECKING:  #47 (line in Coconut source)
    _coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #48 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #48 (line in Coconut source)
    if TYPE_CHECKING:  #48 (line in Coconut source)
        Wear = _coconut.TypeAliasType("Wear", 'T.Any', type_params=(_coconut_typevar_F_0, _coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        Wear = _coconut_type_alias('Wear', 'T.Any', _coconut.globals(), None, None, (_coconut_typevar_F_0, _coconut_typevar_A_0,))  #48 (line in Coconut source)

else:  #49 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #50 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #50 (line in Coconut source)
    class Wear(_coconut.typing.Generic[_coconut_typevar_F_1, _coconut_typevar_A_1]):  #50 (line in Coconut source)
        """
        type family Wear t f a
        -- Wear[F, A] is the type F A of a field: Wear[Maybe, int] is
        --  Maybe[int], Wear[Either[str, T.Any], int] is Either[str, int], and
        --  Wear[Bare, int] is int. Pyright doesn't look inside it, as Python
        --  has no parameters that stand for a type like Maybe.
        """  #57 (line in Coconut source)

        if TYPE_CHECKING:  #59 (line in Coconut source)
            @staticmethod  #59 (line in Coconut source)
            @_coconut_tco  #59 (line in Coconut source)
            def __family__(func: T.Any, tp: T.Any) -> T.Any:  #59 (line in Coconut source)

                _coconut_case_instance_0 = _coconut.instance_of(T.TypeVar, _coconut.typing.cast(T.TypeVar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #62 (line in Coconut source)
                if _coconut.is_instance(func, _coconut_case_instance_0):  #62 (line in Coconut source)
                    _coconut_case_func_0 = func  #62 (line in Coconut source)
                    return None  #62 (line in Coconut source)
                _coconut_case_func_1 = func  #63 (line in Coconut source)
                _coconut_case_tp_0 = tp  #63 (line in Coconut source)
                if _coconut_case_func_1 is Bare:  #63 (line in Coconut source)
                    return _coconut_case_tp_0  #63 (line in Coconut source)
                _coconut_case_func_2 = func  #64 (line in Coconut source)
                if _coconut_case_func_2 is T.Any:  #64 (line in Coconut source)
                    return T.Any  #64 (line in Coconut source)
                return _applied(func, tp)  #65 (line in Coconut source)


        # What each field of a record is:


        else:  #59 (line in Coconut source)
            @staticmethod  #59 (line in Coconut source)
            @_coconut_tco  #60 (line in Coconut source)
            @_coconut_match_params('0 func, tp', {"func": 'T.Any', "tp": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #60 (line in Coconut source)
            def __family__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

                _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #60 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #60 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
                _coconut_match_kwargs_store = _coconut_match_kwargs  #60 (line in Coconut source)
                if not _coconut_match_check_0:  #62 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #62 (line in Coconut source)
                        if (isinstance)(_coconut_match_args[0], T.TypeVar):  #62 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_args[0]  #62 (line in Coconut source)
                            if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                _coconut_match_check_0 = True  #62 (line in Coconut source)
                    if _coconut_match_check_0:  #62 (line in Coconut source)
                        func = _coconut_match_set_name_func  #62 (line in Coconut source)

                        return None  #62 (line in Coconut source)

                if not _coconut_match_check_0:  #63 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #63 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #63 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_3  #63 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_4  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
                    if _coconut_match_check_0:  #63 (line in Coconut source)
                        func = _coconut_match_set_name_func  #63 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #63 (line in Coconut source)
                        if func is Bare:  #63 (line in Coconut source)

                            return tp  #63 (line in Coconut source)
                        else:  #63 (line in Coconut source)
                            _coconut_match_check_0 = False  #63 (line in Coconut source)

                if not _coconut_match_check_0:  #64 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #64 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_args[0]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
                    if _coconut_match_check_0:  #64 (line in Coconut source)
                        func = _coconut_match_set_name_func  #64 (line in Coconut source)
                        if func is T.Any:  #64 (line in Coconut source)

                            return T.Any  #64 (line in Coconut source)
                        else:  #64 (line in Coconut source)
                            _coconut_match_check_0 = False  #64 (line in Coconut source)

                if not _coconut_match_check_0:  #65 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #65 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #65 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_5  #65 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_6  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
                    if _coconut_match_check_0:  #65 (line in Coconut source)
                        func = _coconut_match_set_name_func  #65 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #65 (line in Coconut source)

                        return _coconut_tail_call_of(_applied)(func, tp)  #65 (line in Coconut source)






                if _coconut_match_check_0 is False:  #60 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case def __family__', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #65 (line in Coconut source)

class Level(_coconut.NamedTuple("Level", [("which", 'int'), ("letter", 'str')])):  #71 (line in Coconut source)
    """Which parameter of a type is the functor, counting from the last, and what the names of its class methods start with."""  #72 (line in Coconut source)

    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('which', 'letter')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        which: int  #71 (line in Coconut source)
        letter: str  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (which, letter,) = _coconut.data_field_getters(2)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)

    def named(self, name: str) -> str:  #74 (line in Coconut source)
        return f"__{self.letter}{name}__"  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('which', 'letter'))  #74 (line in Coconut source)

class _coconut_union_Place(_coconut.union_base):  #77 (line in Coconut source)
    """How a field takes part."""  #78 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    if TYPE_CHECKING:  #77 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Worn], _coconut.typing.Type[Nested], _coconut.typing.Type[Within], _coconut.typing.Type[Plain]], ...]]'  #77 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Place]]'  #77 (line in Coconut source)
    else:  #77 (line in Coconut source)
        _coconut_union_variants = ('Worn', 'Nested', 'Within', 'Plain')  #77 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Place = _coconut.class_named(_coconut_py_str('Place'))(_coconut_union_Place)  #77 (line in Coconut source)
class Worn(_coconut_union_Place, _coconut.NamedTuple("Worn", [("tp", 'T.Any')]), _coconut.union_variant):  # Wear[F, tp]  #79 (line in Coconut source)
    __slots__ = ()  # Wear[F, tp]  #79 (line in Coconut source)
    _coconut_is_data = True  # Wear[F, tp]  #79 (line in Coconut source)
    __match_args__ = ('tp',)  # Wear[F, tp]  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # Wear[F, tp]  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # Wear[F, tp]  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # Wear[F, tp]  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # Wear[F, tp]  #79 (line in Coconut source)
    def __eq__(self, other):  # Wear[F, tp]  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # Wear[F, tp]  #79 (line in Coconut source)
    def __hash__(self):  # Wear[F, tp]  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # Wear[F, tp]  #79 (line in Coconut source)
    if not TYPE_CHECKING:  # Wear[F, tp]  #79 (line in Coconut source)
        tp: T.Any  # Wear[F, tp]  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # Wear[F, tp]  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # Wear[F, tp]  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # Wear[F, tp]  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # Wear[F, tp]  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # Wear[F, tp]  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp,) = _coconut.data_field_getters(1)  # Wear[F, tp]  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # Wear[F, tp]  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp',))  # Wear[F, tp]  #79 (line in Coconut source)
class Nested(_coconut_union_Place, _coconut.NamedTuple("Nested", [("tp", 'T.Any')]), _coconut.union_variant):  # another type that has the functor as a parameter  #80 (line in Coconut source)
    __slots__ = ()  # another type that has the functor as a parameter  #80 (line in Coconut source)
    _coconut_is_data = True  # another type that has the functor as a parameter  #80 (line in Coconut source)
    __match_args__ = ('tp',)  # another type that has the functor as a parameter  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # another type that has the functor as a parameter  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # another type that has the functor as a parameter  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # another type that has the functor as a parameter  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # another type that has the functor as a parameter  #80 (line in Coconut source)
    def __eq__(self, other):  # another type that has the functor as a parameter  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # another type that has the functor as a parameter  #80 (line in Coconut source)
    def __hash__(self):  # another type that has the functor as a parameter  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # another type that has the functor as a parameter  #80 (line in Coconut source)
    if not TYPE_CHECKING:  # another type that has the functor as a parameter  #80 (line in Coconut source)
        tp: T.Any  # another type that has the functor as a parameter  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # another type that has the functor as a parameter  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # another type that has the functor as a parameter  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # another type that has the functor as a parameter  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # another type that has the functor as a parameter  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # another type that has the functor as a parameter  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp,) = _coconut.data_field_getters(1)  # another type that has the functor as a parameter  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # another type that has the functor as a parameter  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp',))  # another type that has the functor as a parameter  #80 (line in Coconut source)
class Within(_coconut_union_Place, _coconut.NamedTuple("Within", [("place", 'Place')]), _coconut.union_variant):  # in each of the elements of a structure  #81 (line in Coconut source)
    __slots__ = ()  # in each of the elements of a structure  #81 (line in Coconut source)
    _coconut_is_data = True  # in each of the elements of a structure  #81 (line in Coconut source)
    __match_args__ = ('place',)  # in each of the elements of a structure  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # in each of the elements of a structure  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # in each of the elements of a structure  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # in each of the elements of a structure  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # in each of the elements of a structure  #81 (line in Coconut source)
    def __eq__(self, other):  # in each of the elements of a structure  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # in each of the elements of a structure  #81 (line in Coconut source)
    def __hash__(self):  # in each of the elements of a structure  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # in each of the elements of a structure  #81 (line in Coconut source)
    if not TYPE_CHECKING:  # in each of the elements of a structure  #81 (line in Coconut source)
        place: Place  # in each of the elements of a structure  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # in each of the elements of a structure  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # in each of the elements of a structure  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # in each of the elements of a structure  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # in each of the elements of a structure  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # in each of the elements of a structure  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (place,) = _coconut.data_field_getters(1)  # in each of the elements of a structure  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # in each of the elements of a structure  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('place',))  # in each of the elements of a structure  #81 (line in Coconut source)
class Plain(_coconut_union_Place, _coconut.NamedTuple("Plain", [("tp", 'T.Any')]), _coconut.union_variant):  # not at all  #82 (line in Coconut source)
    __slots__ = ()  # not at all  #82 (line in Coconut source)
    _coconut_is_data = True  # not at all  #82 (line in Coconut source)
    __match_args__ = ('tp',)  # not at all  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # not at all  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # not at all  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # not at all  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # not at all  #82 (line in Coconut source)
    def __eq__(self, other):  # not at all  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # not at all  #82 (line in Coconut source)
    def __hash__(self):  # not at all  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # not at all  #82 (line in Coconut source)
    if not TYPE_CHECKING:  # not at all  #82 (line in Coconut source)
        tp: T.Any  # not at all  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # not at all  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # not at all  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # not at all  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # not at all  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # not at all  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp,) = _coconut.data_field_getters(1)  # not at all  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # not at all  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp',))  # not at all  #82 (line in Coconut source)


if TYPE_CHECKING:  #77 (line in Coconut source)
    Place: _coconut.typing.TypeAlias = Worn | Nested | Within | Plain  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    _coconut_union_Place.__union_variants__ = (Worn, Nested, Within, Plain)  #77 (line in Coconut source)
    _coconut_union_Place.__union__ = _coconut_union_Place  #77 (line in Coconut source)
    Place = _coconut_union_Place  #77 (line in Coconut source)

def _mentions(tp: T.Any, param: T.Any) -> bool:  #85 (line in Coconut source)
    """Whether a type is a parameter, or has it somewhere inside."""  #86 (line in Coconut source)
    return same_type(tp, param) or any(  #87 (line in Coconut source)
        (_mentions(arg, param) for arg in T.get_args(unalias(tp))))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mentions)  #85 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    def _place_of(level: Level, tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], param: T.Any, known: T.Dict[str, T.Any]) -> Place:  #92 (line in Coconut source)
        """What a field is, given its type (in parts too), and the arguments of the record's that are known."""  #92 (line in Coconut source)

        _coconut_case_tp_1 = tp  #102 (line in Coconut source)
        _coconut_case_param_0 = param  #102 (line in Coconut source)
        if not _mentions(_coconut_case_tp_1, _coconut_case_param_0):  #102 (line in Coconut source)
            return Plain(substitute(_coconut_case_tp_1, known))  #103 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #104 (line in Coconut source)
        _coconut_case_item_0 = args  #104 (line in Coconut source)
        if _coconut.bool():  #104 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #104 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #104 (line in Coconut source)
            _coconut_case_origin_0 = origin  #104 (line in Coconut source)
            func = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            _coconut_case_tp_2 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            _coconut_case_param_1 = param  #111 (line in Coconut source)
            if _coconut_case_origin_0 is Wear and same_type(func, _coconut_case_param_1):  #111 (line in Coconut source)
                return Worn(substitute(_coconut_case_tp_2, known))  #112 (line in Coconut source)
        _coconut_case_tp_3 = tp  #113 (line in Coconut source)
        _coconut_case_param_2 = param  #113 (line in Coconut source)
        if (len(args) >= level.which  #121 (line in Coconut source)
                and same_type(args[-level.which], _coconut_case_param_2)  #122 (line in Coconut source)
                and sum((_mentions(arg, _coconut_case_param_2) for arg in args)) == 1):  #123 (line in Coconut source)
            return Nested(substitute(_coconut_case_tp_3, known))  #125 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #126 (line in Coconut source)
        _coconut_case_item_1 = args  #126 (line in Coconut source)
        if _coconut.bool():  #126 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #126 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #126 (line in Coconut source)
            _coconut_case_origin_1 = origin  #126 (line in Coconut source)
            last = _coconut_case_item_1[-1]  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)
            others = _coconut.list(_coconut_case_item_1)[0:-1]  #133 (line in Coconut source)
            _coconut_case_param_3 = param  #133 (line in Coconut source)
            if _coconut_case_origin_1 is not T.Union and not any((_mentions(arg, _coconut_case_param_3) for arg in others)):  #133 (line in Coconut source)
                return Within(_place(level, last, _coconut_case_param_3, known))  #134 (line in Coconut source)
        raise TypeError(  #136 (line in Coconut source)
            f"can't tell what to do with {param} in a field of type {tp}, so the type needs methods of its own")  #137 (line in Coconut source)


else:  #92 (line in Coconut source)
    @_coconut_match_params('0 level, tp, origin, args, param, known', {"level": 'Level', "tp": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "param": 'T.Any', "known": 'T.Dict[str, T.Any]', "return": 'Place'})  #92 (line in Coconut source)
    def _place_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
        """What a field is, given its type (in parts too), and the arguments of the record's that are known."""  #92 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #92 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not _coconut_match_check_1:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 6) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("param" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("known" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #102 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("param")  #102 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("known")  #102 (line in Coconut source)
                _coconut_match_set_name_param = _coconut_match_temp_7  #102 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_temp_8  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #102 (line in Coconut source)
                param = _coconut_match_set_name_param  #102 (line in Coconut source)
                known = _coconut_match_set_name_known  #102 (line in Coconut source)
                if not _mentions(tp, param):  #102 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #102 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #102 (line in Coconut source)

                    return Plain(substitute(tp, known))  #103 (line in Coconut source)
                else:  #102 (line in Coconut source)
                    _coconut_match_check_1 = False  #102 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 6) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("param" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("known" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[2]  #104 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3]  #104 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("param")  #104 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("known")  #104 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2):  #104 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_9[0]  #104 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_9[1]  #104 (line in Coconut source)
                    _coconut_match_set_name_param = _coconut_match_temp_10  #104 (line in Coconut source)
                    _coconut_match_set_name_known = _coconut_match_temp_11  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #104 (line in Coconut source)
                func = _coconut_match_set_name_func  #104 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #104 (line in Coconut source)
                param = _coconut_match_set_name_param  #104 (line in Coconut source)
                known = _coconut_match_set_name_known  #104 (line in Coconut source)
                if origin is Wear and same_type(func, param):  #111 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #104 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #104 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #104 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, origin, (func, tp), param, known, if origin is Wear and same_type(func, param))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)

                    return Worn(substitute(tp, known))  #112 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    _coconut_match_check_1 = False  #104 (line in Coconut source)

        if not _coconut_match_check_1:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 6) and ("level" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("param" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("known" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #113 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #113 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("args")  #113 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("param")  #113 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("known")  #113 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_12  #113 (line in Coconut source)
                _coconut_match_set_name_param = _coconut_match_temp_13  #113 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_temp_14  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_1 = True  #113 (line in Coconut source)
            if _coconut_match_check_1:  #113 (line in Coconut source)
                level = _coconut_match_set_name_level  #113 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #113 (line in Coconut source)
                args = _coconut_match_set_name_args  #113 (line in Coconut source)
                param = _coconut_match_set_name_param  #113 (line in Coconut source)
                known = _coconut_match_set_name_known  #113 (line in Coconut source)
                if not TYPE_CHECKING:  #113 (line in Coconut source)
                    args, = _coconut_match_iterators_0.give_all(args)  #113 (line in Coconut source)
                if (len(args) >= level.which  #121 (line in Coconut source)
                        and same_type(args[-level.which], param)  #122 (line in Coconut source)
                        and sum((_mentions(arg, param) for arg in args)) == 1):  #123 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #113 (line in Coconut source)
                        args, = _coconut_match_iterators_0.finish((0,), args)  #113 (line in Coconut source)

                    return Nested(substitute(tp, known))  #125 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_1 = False  #113 (line in Coconut source)

        if not _coconut_match_check_1:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 6) and ("level" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("param" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("known" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[3]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)):  #126 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[0]  #126 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[2]  #126 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[3]), _coconut_match_args[3])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[3]) is not _coconut.list else _coconut_match_args[3]  #126 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("param")  #126 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("known")  #126 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_15) >= 1:  #126 (line in Coconut source)
                        _coconut_match_set_name_last = _coconut_match_temp_15[-1]  #126 (line in Coconut source)
                        _coconut_match_set_name_param = _coconut_match_temp_16  #126 (line in Coconut source)
                        _coconut_match_set_name_known = _coconut_match_temp_17  #126 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_15[:-1]  #126 (line in Coconut source)
                        _coconut_match_set_name_others = _coconut_match_temp_18  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_1 = True  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                level = _coconut_match_set_name_level  #126 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #126 (line in Coconut source)
                last = _coconut_match_set_name_last  #126 (line in Coconut source)
                others = _coconut_match_set_name_others  #126 (line in Coconut source)
                param = _coconut_match_set_name_param  #126 (line in Coconut source)
                known = _coconut_match_set_name_known  #126 (line in Coconut source)
                if origin is not T.Union and not any((_mentions(arg, param) for arg in others)):  #133 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #126 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #126 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[3], _coconut.str_like_types))):  #126 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(level, _, origin, (*others, last), param, known, if origin is not T.Union and not any(_mentions(arg, param) for arg in others))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)

                    return Within(_place(level, last, param, known))  #134 (line in Coconut source)
                else:  #133 (line in Coconut source)
                    _coconut_match_check_1 = False  #126 (line in Coconut source)

        if not _coconut_match_check_1:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("tp" not in _coconut_match_kwargs) and ("param" not in _coconut_match_kwargs):  #135 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[1]  #135 (line in Coconut source)
                _coconut_match_set_name_param = _coconut_match_args[4]  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_1 = True  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #135 (line in Coconut source)
                param = _coconut_match_set_name_param  #135 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #135 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #135 (line in Coconut source)

                raise TypeError(  #136 (line in Coconut source)
                    f"can't tell what to do with {param} in a field of type {tp}, so the type needs methods of its own")  #137 (line in Coconut source)



        if _coconut_match_check_1 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _place_of', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




@_coconut_tco  #141 (line in Coconut source)
def _place(level: Level, tp: T.Any, param: T.Any, known: T.Dict[str, T.Any]) -> Place:  #141 (line in Coconut source)
    _coconut_where_u_0 = unalias(tp)  #143 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #144 (line in Coconut source)


    return _coconut_tail_call_of(_place_of)(level, _coconut_where_u_0, _coconut_where_origin_0, _elements(_coconut_where_origin_0, _coconut_where_args_0), param, known)  #142 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_place)  #141 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    def _elements(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.Tuple[T.Any, ...]:  #147 (line in Coconut source)
        """A type's arguments, but just the elements' for a tuple of any length."""  #147 (line in Coconut source)

        _coconut_case_item_2 = origin  #150 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #150 (line in Coconut source)
        _coconut_case_item_3 = args  #150 (line in Coconut source)
        if _coconut.bool():  #150 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #150 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #150 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #150 (line in Coconut source)
            each = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #150 (line in Coconut source)
            return (each,)  #150 (line in Coconut source)
        _coconut_case_item_5 = origin  #151 (line in Coconut source)
        if _coconut.bool():  #151 (line in Coconut source)
            if len(args) > 1:  #151 (line in Coconut source)
                return (*args, T.Any)  #151 (line in Coconut source)
        return args  #152 (line in Coconut source)


else:  #147 (line in Coconut source)
    @_coconut_match_params('1 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'T.Tuple[T.Any, ...]'})  #147 (line in Coconut source)
    def _elements(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)
        """A type's arguments, but just the elements' for a tuple of any length."""  #147 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #147 (line in Coconut source)
        if not _coconut_match_check_2:  #150 (line in Coconut source)
            if _coconut_match_args_len == 2:  #150 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #150 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #150 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2) and (_coconut_match_temp_19[1] == Ellipsis):  #150 (line in Coconut source)
                        _coconut_match_set_name_each = _coconut_match_temp_19[0]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_2 = True  #150 (line in Coconut source)
            if _coconut_match_check_2:  #150 (line in Coconut source)
                each = _coconut_match_set_name_each  #150 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #150 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (each, ==Ellipsis))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)

                return (each,)  #150 (line in Coconut source)

        if not _coconut_match_check_2:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #151 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #151 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_20  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_2 = True  #151 (line in Coconut source)
            if _coconut_match_check_2:  #151 (line in Coconut source)
                args = _coconut_match_set_name_args  #151 (line in Coconut source)
                if len(args) > 1:  #151 (line in Coconut source)

                    return (*args, T.Any)  #151 (line in Coconut source)
                else:  #151 (line in Coconut source)
                    _coconut_match_check_2 = False  #151 (line in Coconut source)

        if not _coconut_match_check_2:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #152 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_21  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_2 = True  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)
                args = _coconut_match_set_name_args  #152 (line in Coconut source)

                return args  #152 (line in Coconut source)



        if _coconut_match_check_2 is False:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _elements', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)




@_functools.lru_cache(maxsize=None)  #155 (line in Coconut source)
@_coconut_lazy_annotated  #156 (line in Coconut source)
def _places(level: Level, con: T.Any, args: T.Tuple[T.Any, ...]) -> T.Tuple[Place, ...]:  #156 (line in Coconut source)
    """What each field of a constructor is, given the arguments of its type if they're known."""  #157 (line in Coconut source)
    owner = (con if (__coconut_none_coalesce_0__ := getattr(con, "__union__", None)) is None else __coconut_none_coalesce_0__)  #158 (line in Coconut source)
    params = getattr(owner, "__parameters__", ())  #159 (line in Coconut source)
    if len(params) < level.which:  #160 (line in Coconut source)
        noInstance(f"Functor{level.letter.upper()}", owner)  #161 (line in Coconut source)
    hints = T.get_type_hints(con) if (hasattr)(con, "__annotations__") else {}  #162 (line in Coconut source)
    known = dict(zip([param.__name__ for param in params], args or params))  #163 (line in Coconut source)
    return tuple(  #164 (line in Coconut source)
        (_place(level, hints.get(name, T.Any), params[-level.which], known)  #165 (line in Coconut source)
        for name in con._fields))  #166 (line in Coconut source)



def _fields_of(x: T.Any) -> T.Tuple[T.Any, ...]:  #170 (line in Coconut source)
    return tuple(tuple.__iter__(x))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_of)  #170 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _is_record(x: T.Any) -> bool:  #173 (line in Coconut source)
    if TYPE_CHECKING:  #173 (line in Coconut source)
        return (_coconut.isinstance)(x, tuple) and (hasattr)(x, "_fields")  #173 (line in Coconut source)
    else:  #173 (line in Coconut source)
        _coconut_tail_operand_0 = (_coconut.isinstance)(x, tuple)  #173 (line in Coconut source)
        if not _coconut_tail_operand_0:  #173 (line in Coconut source)
            return _coconut_tail_operand_0  #173 (line in Coconut source)
        return _coconut_tail_call_of((hasattr))(x, "_fields")  #173 (line in Coconut source)



# FunctorB and FunctorT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_record)  #173 (line in Coconut source)


if TYPE_CHECKING:  #179 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    def mapped(level: Level, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #179 (line in Coconut source)
        """A record with a function done to what each field wears."""  #179 (line in Coconut source)

        _coconut_case_x_0 = x  #182 (line in Coconut source)
        if (defines)(_coconut_case_x_0, level.named("map")):  #182 (line in Coconut source)
            return method(_coconut_case_x_0, level.named("map"))(func)  #183 (line in Coconut source)
        _coconut_case_item_6 = x  #184 (line in Coconut source)
        if _coconut.bool():  #184 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #184 (line in Coconut source)
            return type(_coconut_case_x_1)(  #184 (line in Coconut source)
                *map(  #185 (line in Coconut source)
                    _coconut_lambda_partial(_map_in, lambda _, y: func(y), lambda _, y: mapped(level, func, y)),  #186 (line in Coconut source)
                    _places(level, type(_coconut_case_x_1), ()),  #187 (line in Coconut source)
                    _fields_of(_coconut_case_x_1)))  #188 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #191 (line in Coconut source)
        return noInstance(f"Functor{level.letter.upper()}", _coconut_case_x_2)  #191 (line in Coconut source)


else:  #179 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    @_coconut_match_params('0 level, func, x', {"level": 'Level', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #179 (line in Coconut source)
    def mapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)
        """A record with a function done to what each field wears."""  #179 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #179 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #179 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #179 (line in Coconut source)
        if not _coconut_match_check_3:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #182 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #182 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #182 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_22  #182 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_23  #182 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_3 = True  #182 (line in Coconut source)
            if _coconut_match_check_3:  #182 (line in Coconut source)
                level = _coconut_match_set_name_level  #182 (line in Coconut source)
                func = _coconut_match_set_name_func  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  #182 (line in Coconut source)
                if (defines)(x, level.named("map")):  #182 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, level.named("map")))(func)  #183 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_3 = False  #182 (line in Coconut source)

        if not _coconut_match_check_3:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #184 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #184 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #184 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_25  #184 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_26  #184 (line in Coconut source)
                if (_is_record)(_coconut_match_temp_27):  #184 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_3 = True  #184 (line in Coconut source)
            if _coconut_match_check_3:  #184 (line in Coconut source)
                level = _coconut_match_set_name_level  #184 (line in Coconut source)
                func = _coconut_match_set_name_func  #184 (line in Coconut source)
                x = _coconut_match_set_name_x  #184 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(  #184 (line in Coconut source)
                    *map(  #185 (line in Coconut source)
                        _coconut_lambda_partial(_map_in, lambda _, y: func(y), lambda _, y: mapped(level, func, y)),  #186 (line in Coconut source)
                        _places(level, type(x), ()),  #187 (line in Coconut source)
                        _fields_of(x)))  #188 (line in Coconut source)

        if not _coconut_match_check_3:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("level" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #191 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #191 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_3 = True  #191 (line in Coconut source)
            if _coconut_match_check_3:  #191 (line in Coconut source)
                level = _coconut_match_set_name_level  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  #191 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)(f"Functor{level.letter.upper()}", x)  #191 (line in Coconut source)



        if _coconut_match_check_3 is False:  #179 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapped', _coconut_match_args, _coconut_match_kwargs)  #179 (line in Coconut source)




if TYPE_CHECKING:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def _map_in(worn: _coconut.typing.Callable[[T.Any, T.Any], T.Any], nested: _coconut.typing.Callable[[T.Any, T.Any], T.Any], place: Place, x: T.Any) -> T.Any:  #194 (line in Coconut source)
        """A field with one function done to what it wears, and another to records inside it, which are given their types too."""  #194 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #194 (line in Coconut source)
            if _coconut.isinstance(place, Worn) or _coconut.isinstance(place, Nested) or _coconut.isinstance(place, Within) or _coconut.isinstance(place, Plain):  #194 (line in Coconut source)
                pass  #194 (line in Coconut source)
            else:  #194 (line in Coconut source)
                _coconut.match_must_be_total(place)  #194 (line in Coconut source)
        if _coconut.isinstance(place, Worn):  #202 (line in Coconut source)
            _coconut_case_tp_4 = place.tp  #202 (line in Coconut source)
            return worn(_coconut_case_tp_4, x)  #202 (line in Coconut source)
        if _coconut.isinstance(place, Nested):  #203 (line in Coconut source)
            _coconut_case_tp_5 = place.tp  #203 (line in Coconut source)
            return nested(_coconut_case_tp_5, x)  #203 (line in Coconut source)
        if _coconut.isinstance(place, Within):  #204 (line in Coconut source)
            _coconut_case_place_0 = place.place  #204 (line in Coconut source)
            xs = x  #204 (line in Coconut source)
            return fmap(_coconut_partial(_map_in, worn, nested, _coconut_case_place_0), xs)  #204 (line in Coconut source)
        if _coconut.isinstance(place, Plain):  #205 (line in Coconut source)
            return x  #205 (line in Coconut source)


        # ConstraintsB and ConstraintsT:


        raise _coconut.NotImplementedError  #194 (line in Coconut source)
else:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    @_coconut_match_params('3 worn, nested, place, x', {"worn": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "nested": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "place": 'Place', "x": 'T.Any', "return": 'T.Any'})  #194 (line in Coconut source)
    def _map_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
        """A field with one function done to what it wears, and another to records inside it, which are given their types too."""  #194 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #194 (line in Coconut source)
        if not _coconut_match_check_4:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("worn" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_set_name_worn = _coconut_match_args[0]  #202 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2]  #202 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Worn):  #202 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Worn and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, Worn, 'Worn', 1)  #202 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #202 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #202 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_31[0]  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_4 = True  #202 (line in Coconut source)
            if _coconut_match_check_4:  #202 (line in Coconut source)
                worn = _coconut_match_set_name_worn  #202 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #202 (line in Coconut source)
                x = _coconut_match_set_name_x  #202 (line in Coconut source)

                return _coconut_tail_call_of(worn)(tp, x)  #202 (line in Coconut source)

        if not _coconut_match_check_4:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("nested" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut_match_args[1]  #203 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2]  #203 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Nested):  #203 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is Nested and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, Nested, 'Nested', 1)  #203 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_33  #203 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #203 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_34[0]  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_4 = True  #203 (line in Coconut source)
            if _coconut_match_check_4:  #203 (line in Coconut source)
                nested = _coconut_match_set_name_nested  #203 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #203 (line in Coconut source)
                x = _coconut_match_set_name_x  #203 (line in Coconut source)

                return _coconut_tail_call_of(nested)(tp, x)  #203 (line in Coconut source)

        if not _coconut_match_check_4:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("worn" not in _coconut_match_kwargs) and ("nested" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("xs" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_set_name_worn = _coconut_match_args[0]  #204 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut_match_args[1]  #204 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #204 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("xs")  #204 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Within):  #204 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is Within and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, Within, 'Within', 1)  #204 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_36  #204 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #204 (line in Coconut source)
                        _coconut_match_set_name_place = _coconut_match_temp_37[0]  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_4 = True  #204 (line in Coconut source)
            if _coconut_match_check_4:  #204 (line in Coconut source)
                worn = _coconut_match_set_name_worn  #204 (line in Coconut source)
                nested = _coconut_match_set_name_nested  #204 (line in Coconut source)
                place = _coconut_match_set_name_place  #204 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #204 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_partial(_map_in, worn, nested, place), xs)  #204 (line in Coconut source)

        if not _coconut_match_check_4:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2]  #205 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #205 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Plain):  #205 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is Plain and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, Plain, 'Plain', 1)  #205 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_39  #205 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #205 (line in Coconut source)
                        if not _coconut_match_kwargs:  #205 (line in Coconut source)
                            _coconut_match_check_4 = True  #205 (line in Coconut source)
            if _coconut_match_check_4:  #205 (line in Coconut source)
                x = _coconut_match_set_name_x  #205 (line in Coconut source)

                return x  #205 (line in Coconut source)






        if _coconut_match_check_4 is False:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _map_in', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)




class Dict(_coconut.NamedTuple("Dict", [("typ", 'T.Any')])):  #211 (line in Coconut source)
    """
    data Dict c a where Dict :: c a => Dict c a
    -- the type of a field, which is what tells which instance of a type
    --  class it has
    """  #216 (line in Coconut source)


    __slots__ = ()  #211 (line in Coconut source)
    _coconut_is_data = True  #211 (line in Coconut source)
    __match_args__ = ('typ',)  #211 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #211 (line in Coconut source)
    def __eq__(self, other):  #211 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #211 (line in Coconut source)
    def __hash__(self):  #211 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #211 (line in Coconut source)
    if not TYPE_CHECKING:  #211 (line in Coconut source)
        typ: T.Any  #211 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #211 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #211 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #211 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #211 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #211 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (typ,) = _coconut.data_field_getters(1)  #211 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #211 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('typ',))  #211 (line in Coconut source)

if TYPE_CHECKING:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def with_types(level: Level, x: T.Any, args: T.Tuple[T.Any, ...]=_coconut.typing.cast(_coconut.typing.Any, ...)) -> T.Any:  #219 (line in Coconut source)
        """A record whose fields wear Pair(Dict(tp), x) for each x of a type that wears tp."""  #219 (line in Coconut source)

        _coconut_case_x_3 = x  #222 (line in Coconut source)
        if (defines)(_coconut_case_x_3, level.named("addDicts")):  #222 (line in Coconut source)
            return method(_coconut_case_x_3, level.named("addDicts"))()  #223 (line in Coconut source)
        _coconut_case_item_7 = x  #224 (line in Coconut source)
        if _coconut.bool():  #224 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #224 (line in Coconut source)
            return type(_coconut_case_x_4)(  #224 (line in Coconut source)
                *map(  #225 (line in Coconut source)
                    _coconut_lambda_partial(_map_in,  #226 (line in Coconut source)
                        lambda tp, y: Pair(Dict(tp), y),  #227 (line in Coconut source)
                        lambda tp, y: with_types(level, y, type_parts(tp)[1])),  #228 (line in Coconut source)
                    _places(level, type(_coconut_case_x_4), args),  #230 (line in Coconut source)
                    _fields_of(_coconut_case_x_4)))  #231 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #234 (line in Coconut source)
        return noInstance(f"Constraints{level.letter.upper()}", _coconut_case_x_5)  #234 (line in Coconut source)


# TraversableB and TraversableT:


else:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    @_coconut_match_params('0 level, x, args=()', {"level": 'Level', "x": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'T.Any'})  #219 (line in Coconut source)
    def with_types(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)
        """A record whose fields wear Pair(Dict(tp), x) for each x of a type that wears tp."""  #219 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #219 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #219 (line in Coconut source)
        if not _coconut_match_check_5:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 2 and "args" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #222 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #222 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args") if "args" in _coconut_match_kwargs else _coconut_sentinel  #222 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_41  #222 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_42  #222 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_43 is _coconut_sentinel:  #222 (line in Coconut source)
                    _coconut_match_temp_43 = ()  #222 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_43  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_5 = True  #222 (line in Coconut source)
            if _coconut_match_check_5:  #222 (line in Coconut source)
                level = _coconut_match_set_name_level  #222 (line in Coconut source)
                x = _coconut_match_set_name_x  #222 (line in Coconut source)
                args = _coconut_match_set_name_args  #222 (line in Coconut source)
                if (defines)(x, level.named("addDicts")):  #222 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, level.named("addDicts")))()  #223 (line in Coconut source)
                else:  #222 (line in Coconut source)
                    _coconut_match_check_5 = False  #222 (line in Coconut source)

        if not _coconut_match_check_5:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 2 and "args" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #224 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #224 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args") if "args" in _coconut_match_kwargs else _coconut_sentinel  #224 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_44  #224 (line in Coconut source)
                if (_is_record)(_coconut_match_temp_45):  #224 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_45  #224 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_match_temp_46 is _coconut_sentinel:  #224 (line in Coconut source)
                        _coconut_match_temp_46 = ()  #224 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_46  #224 (line in Coconut source)
                    if not _coconut_match_kwargs:  #224 (line in Coconut source)
                        _coconut_match_check_5 = True  #224 (line in Coconut source)
            if _coconut_match_check_5:  #224 (line in Coconut source)
                level = _coconut_match_set_name_level  #224 (line in Coconut source)
                x = _coconut_match_set_name_x  #224 (line in Coconut source)
                args = _coconut_match_set_name_args  #224 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(  #224 (line in Coconut source)
                    *map(  #225 (line in Coconut source)
                        _coconut_lambda_partial(_map_in,  #226 (line in Coconut source)
                            lambda tp, y: Pair(Dict(tp), y),  #227 (line in Coconut source)
                            lambda tp, y: with_types(level, y, type_parts(tp)[1])),  #228 (line in Coconut source)
                        _places(level, type(x), args),  #230 (line in Coconut source)
                        _fields_of(x)))  #231 (line in Coconut source)

        if not _coconut_match_check_5:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #234 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 2 and "args" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #234 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #234 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args") if "args" in _coconut_match_kwargs else _coconut_sentinel  #234 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_47  #234 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_48  #234 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_49 is _coconut_sentinel:  #234 (line in Coconut source)
                    _coconut_match_temp_49 = ()  #234 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_49  #234 (line in Coconut source)
                if not _coconut_match_kwargs:  #234 (line in Coconut source)
                    _coconut_match_check_5 = True  #234 (line in Coconut source)
            if _coconut_match_check_5:  #234 (line in Coconut source)
                level = _coconut_match_set_name_level  #234 (line in Coconut source)
                x = _coconut_match_set_name_x  #234 (line in Coconut source)
                args = _coconut_match_set_name_args  #234 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)(f"Constraints{level.letter.upper()}", x)  #234 (line in Coconut source)






        if _coconut_match_check_5 is False:  #219 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def with_types', _coconut_match_args, _coconut_match_kwargs)  #219 (line in Coconut source)




if TYPE_CHECKING:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    def traversed(level: Level, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #240 (line in Coconut source)
        """The action that does a function's for what each field wears, and results in a record of their results."""  #240 (line in Coconut source)

        _coconut_case_x_6 = x  #243 (line in Coconut source)
        if (defines)(_coconut_case_x_6, level.named("traverse")):  #243 (line in Coconut source)
            return method(_coconut_case_x_6, level.named("traverse"))(func)  #244 (line in Coconut source)
        _coconut_case_item_8 = x  #245 (line in Coconut source)
        if _coconut.bool():  #245 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #245 (line in Coconut source)
            return _rebuilt(  #245 (line in Coconut source)
                type(_coconut_case_x_7),  #246 (line in Coconut source)
                _places(level, type(_coconut_case_x_7), ()),  #247 (line in Coconut source)
                _fields_of(_coconut_case_x_7),  #248 (line in Coconut source)
                _coconut_partial(_traverse_in, level, func))  #249 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #251 (line in Coconut source)
        return noInstance(f"Traversable{level.letter.upper()}", _coconut_case_x_8)  #251 (line in Coconut source)


else:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    @_coconut_match_params('0 level, func, x', {"level": 'Level', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #240 (line in Coconut source)
    def traversed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)
        """The action that does a function's for what each field wears, and results in a record of their results."""  #240 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #240 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #240 (line in Coconut source)
        if not _coconut_match_check_6:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #243 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #243 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #243 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_50  #243 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_51  #243 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_52  #243 (line in Coconut source)
                if not _coconut_match_kwargs:  #243 (line in Coconut source)
                    _coconut_match_check_6 = True  #243 (line in Coconut source)
            if _coconut_match_check_6:  #243 (line in Coconut source)
                level = _coconut_match_set_name_level  #243 (line in Coconut source)
                func = _coconut_match_set_name_func  #243 (line in Coconut source)
                x = _coconut_match_set_name_x  #243 (line in Coconut source)
                if (defines)(x, level.named("traverse")):  #243 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, level.named("traverse")))(func)  #244 (line in Coconut source)
                else:  #243 (line in Coconut source)
                    _coconut_match_check_6 = False  #243 (line in Coconut source)

        if not _coconut_match_check_6:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #245 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #245 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #245 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #245 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_53  #245 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_54  #245 (line in Coconut source)
                if (_is_record)(_coconut_match_temp_55):  #245 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_55  #245 (line in Coconut source)
                    if not _coconut_match_kwargs:  #245 (line in Coconut source)
                        _coconut_match_check_6 = True  #245 (line in Coconut source)
            if _coconut_match_check_6:  #245 (line in Coconut source)
                level = _coconut_match_set_name_level  #245 (line in Coconut source)
                func = _coconut_match_set_name_func  #245 (line in Coconut source)
                x = _coconut_match_set_name_x  #245 (line in Coconut source)

                return _coconut_tail_call_of(_rebuilt)(  #245 (line in Coconut source)
                    type(x),  #246 (line in Coconut source)
                    _places(level, type(x), ()),  #247 (line in Coconut source)
                    _fields_of(x),  #248 (line in Coconut source)
                    _coconut_partial(_traverse_in, level, func))  #249 (line in Coconut source)

        if not _coconut_match_check_6:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("level" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #251 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #251 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_56  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_6 = True  #251 (line in Coconut source)
            if _coconut_match_check_6:  #251 (line in Coconut source)
                level = _coconut_match_set_name_level  #251 (line in Coconut source)
                x = _coconut_match_set_name_x  #251 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)(f"Traversable{level.letter.upper()}", x)  #251 (line in Coconut source)



        if _coconut_match_check_6 is False:  #240 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def traversed', _coconut_match_args, _coconut_match_kwargs)  #240 (line in Coconut source)




@_coconut_tco  #254 (line in Coconut source)
def _rebuilt(  #254 (line in Coconut source)
    con: T.Any,  #255 (line in Coconut source)
    places: T.Tuple[Place, ...],  #256 (line in Coconut source)
    fields: T.Tuple[T.Any, ...],  #257 (line in Coconut source)
    action_of: _coconut.typing.Callable[[Place, T.Any], T.Any]  #258 (line in Coconut source)
    ) -> T.Any:  #259 (line in Coconut source)
    changing = [i for i, place in enumerate(places) if not (_coconut.isinstance)(place, Plain)]  #260 (line in Coconut source)

    @_coconut_tco  #262 (line in Coconut source)
    def filled(results: _coconut.typing.Iterable[T.Any]) -> T.Any:  #262 (line in Coconut source)
        _coconut_where_new_0 = dict(zip(changing, results))  #264 (line in Coconut source)

        return _coconut_tail_call_of(con)(*(_coconut_where_new_0.get(i, x) for i, x in enumerate(fields)))  #263 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(filled, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #262 (line in Coconut source)


    if changing:  #268 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(filled, sequenceA([action_of(places[i], fields[i]) for i in changing]))  #267 (line in Coconut source)
    return _coconut_tail_call_of(pure)(con(*fields))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuilt)  #254 (line in Coconut source)


if TYPE_CHECKING:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    def _traverse_in(level: Level, func: _coconut.typing.Callable[[T.Any], T.Any], place: Place, x: T.Any) -> T.Any:  #272 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #272 (line in Coconut source)
            if _coconut.isinstance(place, Worn) or _coconut.isinstance(place, Nested) or _coconut.isinstance(place, Within) or _coconut.isinstance(place, Plain):  #272 (line in Coconut source)
                pass  #272 (line in Coconut source)
            else:  #272 (line in Coconut source)
                _coconut.match_must_be_total(place)  #272 (line in Coconut source)
        if _coconut.isinstance(place, Worn):  #274 (line in Coconut source)
            return func(x)  #274 (line in Coconut source)
        if _coconut.isinstance(place, Nested):  #275 (line in Coconut source)
            return traversed(level, func, x)  #275 (line in Coconut source)
        if _coconut.isinstance(place, Within):  #276 (line in Coconut source)
            _coconut_case_place_1 = place.place  #276 (line in Coconut source)
            xs = x  #276 (line in Coconut source)
            return traverse(  #276 (line in Coconut source)
                _coconut_partial(_traverse_in, level, func, _coconut_case_place_1), xs)  #277 (line in Coconut source)
        if _coconut.isinstance(place, Plain):  #279 (line in Coconut source)
            return pure(x)  #279 (line in Coconut source)


        # ApplicativeB and ApplicativeT:


        raise _coconut.NotImplementedError  #272 (line in Coconut source)
else:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    @_coconut_match_params('3 level, func, place, x', {"level": 'Level', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "place": 'Place', "x": 'T.Any', "return": 'T.Any'})  #272 (line in Coconut source)
    def _traverse_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #272 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #272 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #272 (line in Coconut source)
        if not _coconut_match_check_7:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #274 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #274 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2]  #274 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Worn):  #274 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Worn and _coconut.len(_coconut_match_temp_57) == 1 else _coconut_match_data_fields(_coconut_match_temp_57, Worn, 'Worn', 1)  #274 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_58  #274 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_7 = True  #274 (line in Coconut source)
            if _coconut_match_check_7:  #274 (line in Coconut source)
                func = _coconut_match_set_name_func  #274 (line in Coconut source)
                x = _coconut_match_set_name_x  #274 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #274 (line in Coconut source)

        if not _coconut_match_check_7:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("level" not in _coconut_match_kwargs) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #275 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #275 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2]  #275 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Nested):  #275 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is Nested and _coconut.len(_coconut_match_temp_60) == 1 else _coconut_match_data_fields(_coconut_match_temp_60, Nested, 'Nested', 1)  #275 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_61  #275 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_7 = True  #275 (line in Coconut source)
            if _coconut_match_check_7:  #275 (line in Coconut source)
                level = _coconut_match_set_name_level  #275 (line in Coconut source)
                func = _coconut_match_set_name_func  #275 (line in Coconut source)
                x = _coconut_match_set_name_x  #275 (line in Coconut source)

                return _coconut_tail_call_of(traversed)(level, func, x)  #275 (line in Coconut source)

        if not _coconut_match_check_7:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("level" not in _coconut_match_kwargs) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("xs" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #276 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #276 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2]  #276 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("xs")  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, Within):  #276 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is Within and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, Within, 'Within', 1)  #276 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_64  #276 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #276 (line in Coconut source)
                        _coconut_match_set_name_place = _coconut_match_temp_65[0]  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_7 = True  #276 (line in Coconut source)
            if _coconut_match_check_7:  #276 (line in Coconut source)
                level = _coconut_match_set_name_level  #276 (line in Coconut source)
                func = _coconut_match_set_name_func  #276 (line in Coconut source)
                place = _coconut_match_set_name_place  #276 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #276 (line in Coconut source)

                return _coconut_tail_call_of(traverse)(_coconut_partial(  #276 (line in Coconut source)
                    _traverse_in, level, func, place), xs)  #277 (line in Coconut source)

        if not _coconut_match_check_7:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2]  #279 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #279 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, Plain):  #279 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is Plain and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, Plain, 'Plain', 1)  #279 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_67  #279 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #279 (line in Coconut source)
                            _coconut_match_check_7 = True  #279 (line in Coconut source)
            if _coconut_match_check_7:  #279 (line in Coconut source)
                x = _coconut_match_set_name_x  #279 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #279 (line in Coconut source)






        if _coconut_match_check_7 is False:  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _traverse_in', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)




if TYPE_CHECKING:  #285 (line in Coconut source)
    @_coconut_tco  #285 (line in Coconut source)
    def produced(level: Level, x: T.Any, y: T.Any) -> T.Any:  #285 (line in Coconut source)
        """Two records as one, whose fields wear a Pair of what theirs did."""  #285 (line in Coconut source)

        _coconut_case_x_9 = x  #288 (line in Coconut source)
        _coconut_case_y_0 = y  #288 (line in Coconut source)
        if (defines)(_coconut_case_x_9, level.named("prod")):  #288 (line in Coconut source)
            return method(_coconut_case_x_9, level.named("prod"))(_coconut_case_y_0)  #289 (line in Coconut source)
        _coconut_case_item_9 = x  #290 (line in Coconut source)
        if _coconut.bool():  #290 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #290 (line in Coconut source)
            _coconut_case_y_1 = y  #290 (line in Coconut source)
            if type(_coconut_case_x_10) is type(_coconut_case_y_1):  #290 (line in Coconut source)
                return type(_coconut_case_x_10)(  #290 (line in Coconut source)
                    *map(  #291 (line in Coconut source)
                        _coconut_partial(_product_in, level),  #292 (line in Coconut source)
                        _places(level, type(_coconut_case_x_10), ()),  #293 (line in Coconut source)
                        _fields_of(_coconut_case_x_10),  #294 (line in Coconut source)
                        _fields_of(_coconut_case_y_1)))  #295 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #298 (line in Coconut source)
        return noInstance(f"Applicative{level.letter.upper()}", _coconut_case_x_11)  #298 (line in Coconut source)


else:  #285 (line in Coconut source)
    @_coconut_tco  #285 (line in Coconut source)
    @_coconut_match_params('0 level, x, y', {"level": 'Level', "x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #285 (line in Coconut source)
    def produced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #285 (line in Coconut source)
        """Two records as one, whose fields wear a Pair of what theirs did."""  #285 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #285 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #285 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #285 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #285 (line in Coconut source)
        if not _coconut_match_check_8:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #288 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #288 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #288 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #288 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_69  #288 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_70  #288 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_71  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_8 = True  #288 (line in Coconut source)
            if _coconut_match_check_8:  #288 (line in Coconut source)
                level = _coconut_match_set_name_level  #288 (line in Coconut source)
                x = _coconut_match_set_name_x  #288 (line in Coconut source)
                y = _coconut_match_set_name_y  #288 (line in Coconut source)
                if (defines)(x, level.named("prod")):  #288 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, level.named("prod")))(y)  #289 (line in Coconut source)
                else:  #288 (line in Coconut source)
                    _coconut_match_check_8 = False  #288 (line in Coconut source)

        if not _coconut_match_check_8:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #290 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #290 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #290 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #290 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_72  #290 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_74  #290 (line in Coconut source)
                if (_is_record)(_coconut_match_temp_73):  #290 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_73  #290 (line in Coconut source)
                    if not _coconut_match_kwargs:  #290 (line in Coconut source)
                        _coconut_match_check_8 = True  #290 (line in Coconut source)
            if _coconut_match_check_8:  #290 (line in Coconut source)
                level = _coconut_match_set_name_level  #290 (line in Coconut source)
                x = _coconut_match_set_name_x  #290 (line in Coconut source)
                y = _coconut_match_set_name_y  #290 (line in Coconut source)
                if type(x) is type(y):  #290 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(  #290 (line in Coconut source)
                        *map(  #291 (line in Coconut source)
                            _coconut_partial(_product_in, level),  #292 (line in Coconut source)
                            _places(level, type(x), ()),  #293 (line in Coconut source)
                            _fields_of(x),  #294 (line in Coconut source)
                            _fields_of(y)))  #295 (line in Coconut source)
                else:  #290 (line in Coconut source)
                    _coconut_match_check_8 = False  #290 (line in Coconut source)

        if not _coconut_match_check_8:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #298 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("level" not in _coconut_match_kwargs) and ("x" not in _coconut_match_kwargs):  #298 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #298 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #298 (line in Coconut source)
                if not _coconut_match_kwargs:  #298 (line in Coconut source)
                    _coconut_match_check_8 = True  #298 (line in Coconut source)
            if _coconut_match_check_8:  #298 (line in Coconut source)
                level = _coconut_match_set_name_level  #298 (line in Coconut source)
                x = _coconut_match_set_name_x  #298 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)(f"Applicative{level.letter.upper()}", x)  #298 (line in Coconut source)



        if _coconut_match_check_8 is False:  #285 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def produced', _coconut_match_args, _coconut_match_kwargs)  #285 (line in Coconut source)




if TYPE_CHECKING:  #301 (line in Coconut source)
    @_coconut_tco  #301 (line in Coconut source)
    def _product_in(level: Level, place: Place, x: T.Any, y: T.Any) -> T.Any:  #301 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #301 (line in Coconut source)
            if _coconut.isinstance(place, Worn) or _coconut.isinstance(place, Nested) or _coconut.isinstance(place, Within) or _coconut.isinstance(place, Plain):  #301 (line in Coconut source)
                pass  #301 (line in Coconut source)
            else:  #301 (line in Coconut source)
                _coconut.match_must_be_total(place)  #301 (line in Coconut source)
        if _coconut.isinstance(place, Worn):  #303 (line in Coconut source)
            return Pair(x, y)  #303 (line in Coconut source)
        if _coconut.isinstance(place, Nested):  #304 (line in Coconut source)
            return produced(level, x, y)  #304 (line in Coconut source)
        if _coconut.isinstance(place, Within):  #305 (line in Coconut source)
            _coconut_case_place_2 = place.place  #305 (line in Coconut source)
            xs = x  #305 (line in Coconut source)
            ys = y  #305 (line in Coconut source)
            return liftA2(_coconut_partial(_product_in, level, _coconut_case_place_2), xs, ys)  #305 (line in Coconut source)
        if _coconut.isinstance(place, Plain):  #306 (line in Coconut source)
            return mappend(x, y)  #306 (line in Coconut source)


        raise _coconut.NotImplementedError  #301 (line in Coconut source)
else:  #301 (line in Coconut source)
    @_coconut_tco  #301 (line in Coconut source)
    @_coconut_match_params('2 level, place, x, y', {"level": 'Level', "place": 'Place', "x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #301 (line in Coconut source)
    def _product_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #301 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #301 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #301 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #301 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #301 (line in Coconut source)
        if not _coconut_match_check_9:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1]  #303 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #303 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #303 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_75, Worn):  #303 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_temp_75 if _coconut_type(_coconut_match_temp_75) is Worn and _coconut.len(_coconut_match_temp_75) == 1 else _coconut_match_data_fields(_coconut_match_temp_75, Worn, 'Worn', 1)  #303 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_76  #303 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_77  #303 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #303 (line in Coconut source)
                        if not _coconut_match_kwargs:  #303 (line in Coconut source)
                            _coconut_match_check_9 = True  #303 (line in Coconut source)
            if _coconut_match_check_9:  #303 (line in Coconut source)
                x = _coconut_match_set_name_x  #303 (line in Coconut source)
                y = _coconut_match_set_name_y  #303 (line in Coconut source)

                return _coconut_tail_call_of(Pair)(x, y)  #303 (line in Coconut source)

        if not _coconut_match_check_9:  #304 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #304 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("level" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #304 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1]  #304 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #304 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #304 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, Nested):  #304 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is Nested and _coconut.len(_coconut_match_temp_79) == 1 else _coconut_match_data_fields(_coconut_match_temp_79, Nested, 'Nested', 1)  #304 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_80  #304 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_81  #304 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #304 (line in Coconut source)
                        if not _coconut_match_kwargs:  #304 (line in Coconut source)
                            _coconut_match_check_9 = True  #304 (line in Coconut source)
            if _coconut_match_check_9:  #304 (line in Coconut source)
                level = _coconut_match_set_name_level  #304 (line in Coconut source)
                x = _coconut_match_set_name_x  #304 (line in Coconut source)
                y = _coconut_match_set_name_y  #304 (line in Coconut source)

                return _coconut_tail_call_of(produced)(level, x, y)  #304 (line in Coconut source)

        if not _coconut_match_check_9:  #305 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #305 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("level" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ys" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #305 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1]  #305 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #305 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ys")  #305 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_83, Within):  #305 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_temp_83 if _coconut_type(_coconut_match_temp_83) is Within and _coconut.len(_coconut_match_temp_83) == 1 else _coconut_match_data_fields(_coconut_match_temp_83, Within, 'Within', 1)  #305 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_84  #305 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_85  #305 (line in Coconut source)
                    if _coconut_match_temp_86 is not None:  #305 (line in Coconut source)
                        _coconut_match_set_name_place = _coconut_match_temp_86[0]  #305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #305 (line in Coconut source)
                            _coconut_match_check_9 = True  #305 (line in Coconut source)
            if _coconut_match_check_9:  #305 (line in Coconut source)
                level = _coconut_match_set_name_level  #305 (line in Coconut source)
                place = _coconut_match_set_name_place  #305 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #305 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #305 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(_coconut_partial(_product_in, level, place), xs, ys)  #305 (line in Coconut source)

        if not _coconut_match_check_9:  #306 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #306 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[1]  #306 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #306 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_87, Plain):  #306 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_temp_87 if _coconut_type(_coconut_match_temp_87) is Plain and _coconut.len(_coconut_match_temp_87) == 1 else _coconut_match_data_fields(_coconut_match_temp_87, Plain, 'Plain', 1)  #306 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_88  #306 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_89  #306 (line in Coconut source)
                    if _coconut_match_temp_90 is not None:  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_9 = True  #306 (line in Coconut source)
            if _coconut_match_check_9:  #306 (line in Coconut source)
                x = _coconut_match_set_name_x  #306 (line in Coconut source)
                y = _coconut_match_set_name_y  #306 (line in Coconut source)

                return _coconut_tail_call_of(mappend)(x, y)  #306 (line in Coconut source)



        if _coconut_match_check_9 is False:  #301 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _product_in', _coconut_match_args, _coconut_match_kwargs)  #301 (line in Coconut source)




if TYPE_CHECKING:  #309 (line in Coconut source)
    @_coconut_tco  #309 (line in Coconut source)
    def made(level: Level, tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #309 (line in Coconut source)
        """The record of a type whose fields wear what a function gives for their types."""  #309 (line in Coconut source)

        return _made(level, *type_parts(tp), func)  #312 (line in Coconut source)


else:  #309 (line in Coconut source)
    @_coconut_tco  #309 (line in Coconut source)
    @_coconut_match_params('0 level, tp, func', {"level": 'Level', "tp": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #309 (line in Coconut source)
    def made(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #309 (line in Coconut source)
        """The record of a type whose fields wear what a function gives for their types."""  #309 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #309 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #309 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #309 (line in Coconut source)
        if not _coconut_match_check_10:  #312 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)):  #312 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #312 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #312 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #312 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_91  #312 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_92  #312 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_93  #312 (line in Coconut source)
                if not _coconut_match_kwargs:  #312 (line in Coconut source)
                    _coconut_match_check_10 = True  #312 (line in Coconut source)
            if _coconut_match_check_10:  #312 (line in Coconut source)
                level = _coconut_match_set_name_level  #312 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #312 (line in Coconut source)
                func = _coconut_match_set_name_func  #312 (line in Coconut source)

                return _coconut_tail_call_of(_made)(level, *type_parts(tp), func)  #312 (line in Coconut source)



        if _coconut_match_check_10 is False:  #309 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def made', _coconut_match_args, _coconut_match_kwargs)  #309 (line in Coconut source)




if TYPE_CHECKING:  #315 (line in Coconut source)
    @_coconut_tco  #315 (line in Coconut source)
    def _made(level: Level, con: T.Any, args: T.Tuple[T.Any, ...], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #315 (line in Coconut source)

        _coconut_case_con_0 = con  #322 (line in Coconut source)
        if (defines)(_coconut_case_con_0, level.named("pure")):  #322 (line in Coconut source)
            return method(_coconut_case_con_0, level.named("pure"))(func)  #323 (line in Coconut source)
        _coconut_case_con_1 = _coconut_sentinel  #324 (line in Coconut source)
        if (hasattr)(_coconut_case_con_1, "_fields"):  #324 (line in Coconut source)
            return _coconut_case_con_1(*map(_coconut_partial(_made_in, level, func), _places(level, _coconut_case_con_1, args)))  #325 (line in Coconut source)
        _coconut_case_con_2 = _coconut_sentinel  #327 (line in Coconut source)
        return noInstance(f"Applicative{level.letter.upper()}", _coconut_case_con_2)  #327 (line in Coconut source)


else:  #315 (line in Coconut source)
    @_coconut_tco  #315 (line in Coconut source)
    @_coconut_match_params('0 level, con, args, func', {"level": 'Level', "con": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #315 (line in Coconut source)
    def _made(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #315 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #315 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #315 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #315 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #315 (line in Coconut source)
        if not _coconut_match_check_11:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #322 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("level" not in _coconut_match_kwargs) and ("con" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("func" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #322 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_args[1]  #322 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("func")  #322 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_94  #322 (line in Coconut source)
                if not _coconut_match_kwargs:  #322 (line in Coconut source)
                    _coconut_match_check_11 = True  #322 (line in Coconut source)
            if _coconut_match_check_11:  #322 (line in Coconut source)
                level = _coconut_match_set_name_level  #322 (line in Coconut source)
                con = _coconut_match_set_name_con  #322 (line in Coconut source)
                func = _coconut_match_set_name_func  #322 (line in Coconut source)
                if (defines)(con, level.named("pure")):  #322 (line in Coconut source)

                    return _coconut_tail_call_of(method(con, level.named("pure")))(func)  #323 (line in Coconut source)
                else:  #322 (line in Coconut source)
                    _coconut_match_check_11 = False  #322 (line in Coconut source)

        if not _coconut_match_check_11:  #324 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #324 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("func" in _coconut_match_kwargs)):  #324 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #324 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #324 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #324 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("func")  #324 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_95  #324 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_96  #324 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_97  #324 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_98  #324 (line in Coconut source)
                if not _coconut_match_kwargs:  #324 (line in Coconut source)
                    _coconut_match_check_11 = True  #324 (line in Coconut source)
            if _coconut_match_check_11:  #324 (line in Coconut source)
                level = _coconut_match_set_name_level  #324 (line in Coconut source)
                con = _coconut_match_set_name_con  #324 (line in Coconut source)
                args = _coconut_match_set_name_args  #324 (line in Coconut source)
                func = _coconut_match_set_name_func  #324 (line in Coconut source)
                if (hasattr)(con, "_fields"):  #324 (line in Coconut source)

                    return _coconut_tail_call_of(con)(  #324 (line in Coconut source)
                        *map(_coconut_partial(_made_in, level, func), _places(level, con, args)))  #325 (line in Coconut source)
                else:  #324 (line in Coconut source)
                    _coconut_match_check_11 = False  #324 (line in Coconut source)

        if not _coconut_match_check_11:  #327 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #327 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("level" not in _coconut_match_kwargs) and ("con" not in _coconut_match_kwargs):  #327 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #327 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_args[1]  #327 (line in Coconut source)
                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                    _coconut_match_check_11 = True  #327 (line in Coconut source)
            if _coconut_match_check_11:  #327 (line in Coconut source)
                level = _coconut_match_set_name_level  #327 (line in Coconut source)
                con = _coconut_match_set_name_con  #327 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)(f"Applicative{level.letter.upper()}", con)  #327 (line in Coconut source)



        if _coconut_match_check_11 is False:  #315 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _made', _coconut_match_args, _coconut_match_kwargs)  #315 (line in Coconut source)




if TYPE_CHECKING:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    def _made_in(level: Level, func: _coconut.typing.Callable[[T.Any], T.Any], place: Place) -> T.Any:  #330 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #330 (line in Coconut source)
            if _coconut.isinstance(place, Worn) or _coconut.isinstance(place, Nested) or _coconut.isinstance(place, Within) or _coconut.isinstance(place, Plain):  #330 (line in Coconut source)
                pass  #330 (line in Coconut source)
            else:  #330 (line in Coconut source)
                _coconut.match_must_be_total(place)  #330 (line in Coconut source)
        if _coconut.isinstance(place, Worn):  #332 (line in Coconut source)
            _coconut_case_tp_6 = place.tp  #332 (line in Coconut source)
            return func(_coconut_case_tp_6)  #332 (line in Coconut source)
        if _coconut.isinstance(place, Nested):  #333 (line in Coconut source)
            _coconut_case_tp_7 = place.tp  #333 (line in Coconut source)
            return made(level, _coconut_case_tp_7, func)  #333 (line in Coconut source)
        if _coconut.isinstance(place, Within):  #334 (line in Coconut source)
            _coconut_case_place_3 = place.place  #334 (line in Coconut source)
            return pure(_made_in(level, func, _coconut_case_place_3))  #334 (line in Coconut source)
        if _coconut.isinstance(place, Plain):  #335 (line in Coconut source)
            return mempty  #335 (line in Coconut source)


        # DistributiveB and DistributiveT:


        raise _coconut.NotImplementedError  #330 (line in Coconut source)
else:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    @_coconut_match_params('3 level, func, place', {"level": 'Level', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "place": 'Place', "return": 'T.Any'})  #330 (line in Coconut source)
    def _made_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #330 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #330 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #330 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #330 (line in Coconut source)
        if not _coconut_match_check_12:  #332 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #332 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #332 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[2]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_99, Worn):  #332 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_temp_99 if _coconut_type(_coconut_match_temp_99) is Worn and _coconut.len(_coconut_match_temp_99) == 1 else _coconut_match_data_fields(_coconut_match_temp_99, Worn, 'Worn', 1)  #332 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #332 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_100[0]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_12 = True  #332 (line in Coconut source)
            if _coconut_match_check_12:  #332 (line in Coconut source)
                func = _coconut_match_set_name_func  #332 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #332 (line in Coconut source)

                return _coconut_tail_call_of(func)(tp)  #332 (line in Coconut source)

        if not _coconut_match_check_12:  #333 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("level" not in _coconut_match_kwargs) and ("func" not in _coconut_match_kwargs):  #333 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #333 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #333 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[2]  #333 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_101, Nested):  #333 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_temp_101 if _coconut_type(_coconut_match_temp_101) is Nested and _coconut.len(_coconut_match_temp_101) == 1 else _coconut_match_data_fields(_coconut_match_temp_101, Nested, 'Nested', 1)  #333 (line in Coconut source)
                    if _coconut_match_temp_102 is not None:  #333 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_102[0]  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_12 = True  #333 (line in Coconut source)
            if _coconut_match_check_12:  #333 (line in Coconut source)
                level = _coconut_match_set_name_level  #333 (line in Coconut source)
                func = _coconut_match_set_name_func  #333 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #333 (line in Coconut source)

                return _coconut_tail_call_of(made)(level, tp, func)  #333 (line in Coconut source)

        if not _coconut_match_check_12:  #334 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("level" not in _coconut_match_kwargs) and ("func" not in _coconut_match_kwargs):  #334 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #334 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #334 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[2]  #334 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_103, Within):  #334 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_temp_103 if _coconut_type(_coconut_match_temp_103) is Within and _coconut.len(_coconut_match_temp_103) == 1 else _coconut_match_data_fields(_coconut_match_temp_103, Within, 'Within', 1)  #334 (line in Coconut source)
                    if _coconut_match_temp_104 is not None:  #334 (line in Coconut source)
                        _coconut_match_set_name_place = _coconut_match_temp_104[0]  #334 (line in Coconut source)
                        if not _coconut_match_kwargs:  #334 (line in Coconut source)
                            _coconut_match_check_12 = True  #334 (line in Coconut source)
            if _coconut_match_check_12:  #334 (line in Coconut source)
                level = _coconut_match_set_name_level  #334 (line in Coconut source)
                func = _coconut_match_set_name_func  #334 (line in Coconut source)
                place = _coconut_match_set_name_place  #334 (line in Coconut source)

                return _coconut_tail_call_of(pure)(_made_in(level, func, place))  #334 (line in Coconut source)

        if not _coconut_match_check_12:  #335 (line in Coconut source)
            if _coconut_match_args_len == 3:  #335 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[2]  #335 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_105, Plain):  #335 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_temp_105 if _coconut_type(_coconut_match_temp_105) is Plain and _coconut.len(_coconut_match_temp_105) == 1 else _coconut_match_data_fields(_coconut_match_temp_105, Plain, 'Plain', 1)  #335 (line in Coconut source)
                    if _coconut_match_temp_106 is not None:  #335 (line in Coconut source)
                        if not _coconut_match_kwargs:  #335 (line in Coconut source)
                            _coconut_match_check_12 = True  #335 (line in Coconut source)
            if _coconut_match_check_12:  #335 (line in Coconut source)

                return mempty  #335 (line in Coconut source)






        if _coconut_match_check_12 is False:  #330 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _made_in', _coconut_match_args, _coconut_match_kwargs)  #330 (line in Coconut source)




if TYPE_CHECKING:  #341 (line in Coconut source)
    @_coconut_tco  #341 (line in Coconut source)
    def distributed(level: Level, tp: T.Any, xs: T.Any) -> T.Any:  #341 (line in Coconut source)
        """A functor of records of a type as a record whose fields wear the functor around what theirs did."""  #341 (line in Coconut source)

        return _distributed(level, *type_parts(tp), xs)  #344 (line in Coconut source)


else:  #341 (line in Coconut source)
    @_coconut_tco  #341 (line in Coconut source)
    @_coconut_match_params('0 level, tp, xs', {"level": 'Level', "tp": 'T.Any', "xs": 'T.Any', "return": 'T.Any'})  #341 (line in Coconut source)
    def distributed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #341 (line in Coconut source)
        """A functor of records of a type as a record whose fields wear the functor around what theirs did."""  #341 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #341 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #341 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #341 (line in Coconut source)
        if not _coconut_match_check_13:  #344 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #344 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #344 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #344 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_107  #344 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_108  #344 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_109  #344 (line in Coconut source)
                if not _coconut_match_kwargs:  #344 (line in Coconut source)
                    _coconut_match_check_13 = True  #344 (line in Coconut source)
            if _coconut_match_check_13:  #344 (line in Coconut source)
                level = _coconut_match_set_name_level  #344 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #344 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #344 (line in Coconut source)

                return _coconut_tail_call_of(_distributed)(level, *type_parts(tp), xs)  #344 (line in Coconut source)



        if _coconut_match_check_13 is False:  #341 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def distributed', _coconut_match_args, _coconut_match_kwargs)  #341 (line in Coconut source)




if TYPE_CHECKING:  #347 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    def _distributed(level: Level, con: T.Any, args: T.Tuple[T.Any, ...], xs: T.Any) -> T.Any:  #347 (line in Coconut source)

        _coconut_case_con_3 = con  #354 (line in Coconut source)
        _coconut_case_xs_0 = xs  #354 (line in Coconut source)
        if (defines)(_coconut_case_con_3, level.named("distribute")):  #354 (line in Coconut source)
            return method(_coconut_case_con_3, level.named("distribute"))(_coconut_case_xs_0)  #355 (line in Coconut source)
        _coconut_case_con_4 = _coconut_sentinel  #356 (line in Coconut source)
        _coconut_case_xs_1 = xs  #356 (line in Coconut source)
        if (hasattr)(_coconut_case_con_4, "_fields"):  #356 (line in Coconut source)
            return _coconut_case_con_4(*(_distributed_in(level, place, fmap(_coconut_complex_partial(tuple.__getitem__, {1: i}, 2, ()), _coconut_case_xs_1))  #358 (line in Coconut source)
                    for i, place in enumerate(_places(level, _coconut_case_con_4, args))))  #359 (line in Coconut source)
        _coconut_case_con_5 = _coconut_sentinel  #362 (line in Coconut source)
        return noInstance(f"Distributive{level.letter.upper()}", _coconut_case_con_5)  #362 (line in Coconut source)


else:  #347 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    @_coconut_match_params('0 level, con, args, xs', {"level": 'Level', "con": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "xs": 'T.Any', "return": 'T.Any'})  #347 (line in Coconut source)
    def _distributed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #347 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #347 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #347 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #347 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #347 (line in Coconut source)
        if not _coconut_match_check_14:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #354 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("level" not in _coconut_match_kwargs) and ("con" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("xs" in _coconut_match_kwargs)):  #354 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #354 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_args[1]  #354 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("xs")  #354 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_110  #354 (line in Coconut source)
                if not _coconut_match_kwargs:  #354 (line in Coconut source)
                    _coconut_match_check_14 = True  #354 (line in Coconut source)
            if _coconut_match_check_14:  #354 (line in Coconut source)
                level = _coconut_match_set_name_level  #354 (line in Coconut source)
                con = _coconut_match_set_name_con  #354 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #354 (line in Coconut source)
                if (defines)(con, level.named("distribute")):  #354 (line in Coconut source)

                    return _coconut_tail_call_of(method(con, level.named("distribute")))(xs)  #355 (line in Coconut source)
                else:  #354 (line in Coconut source)
                    _coconut_match_check_14 = False  #354 (line in Coconut source)

        if not _coconut_match_check_14:  #356 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #356 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("xs" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #356 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #356 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #356 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("xs")  #356 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_111  #356 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_112  #356 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_113  #356 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_114  #356 (line in Coconut source)
                if not _coconut_match_kwargs:  #356 (line in Coconut source)
                    _coconut_match_check_14 = True  #356 (line in Coconut source)
            if _coconut_match_check_14:  #356 (line in Coconut source)
                level = _coconut_match_set_name_level  #356 (line in Coconut source)
                con = _coconut_match_set_name_con  #356 (line in Coconut source)
                args = _coconut_match_set_name_args  #356 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #356 (line in Coconut source)
                if (hasattr)(con, "_fields"):  #356 (line in Coconut source)

                    return _coconut_tail_call_of(con)(*(  #356 (line in Coconut source)
                            _distributed_in(level, place, fmap(_coconut_complex_partial(tuple.__getitem__, {1: i}, 2, ()), xs))  #358 (line in Coconut source)
                            for i, place in enumerate(_places(level, con, args))))  #359 (line in Coconut source)
                else:  #356 (line in Coconut source)
                    _coconut_match_check_14 = False  #356 (line in Coconut source)

        if not _coconut_match_check_14:  #362 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #362 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("level" not in _coconut_match_kwargs) and ("con" not in _coconut_match_kwargs):  #362 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #362 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_args[1]  #362 (line in Coconut source)
                if not _coconut_match_kwargs:  #362 (line in Coconut source)
                    _coconut_match_check_14 = True  #362 (line in Coconut source)
            if _coconut_match_check_14:  #362 (line in Coconut source)
                level = _coconut_match_set_name_level  #362 (line in Coconut source)
                con = _coconut_match_set_name_con  #362 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)(f"Distributive{level.letter.upper()}", con)  #362 (line in Coconut source)



        if _coconut_match_check_14 is False:  #347 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _distributed', _coconut_match_args, _coconut_match_kwargs)  #347 (line in Coconut source)




if TYPE_CHECKING:  #365 (line in Coconut source)
    @_coconut_tco  #365 (line in Coconut source)
    def _distributed_in(level: Level, place: Place, xs: T.Any) -> T.Any:  #365 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #365 (line in Coconut source)
            if _coconut.isinstance(place, Worn) or _coconut.isinstance(place, Nested) or _coconut.isinstance(place, Within) or _coconut.isinstance(place, Plain):  #365 (line in Coconut source)
                pass  #365 (line in Coconut source)
            else:  #365 (line in Coconut source)
                _coconut.match_must_be_total(place)  #365 (line in Coconut source)
        if _coconut.isinstance(place, Worn):  #367 (line in Coconut source)
            return Compose(xs)  #367 (line in Coconut source)
        if _coconut.isinstance(place, Nested):  #368 (line in Coconut source)
            _coconut_case_tp_8 = place.tp  #368 (line in Coconut source)
            return distributed(level, _coconut_case_tp_8, xs)  #368 (line in Coconut source)
        if _coconut.isinstance(place, Within):  #369 (line in Coconut source)
            _coconut_case_place_4 = place.place  #369 (line in Coconut source)
            from prelude.Data.Distributive import distribute  #370 (line in Coconut source)
            return (fmap)(_coconut_partial(_distributed_in, level, _coconut_case_place_4), distribute(xs))  #371 (line in Coconut source)
        if _coconut.isinstance(place, Plain):  #372 (line in Coconut source)
            _coconut_case_tp_9 = place.tp  #372 (line in Coconut source)
            raise TypeError(  #373 (line in Coconut source)
                f"there's no Distributive{level.letter.upper()} for a type with a field that's just {_coconut_case_tp_9}")  #374 (line in Coconut source)


        # BareB:


        raise _coconut.NotImplementedError  #365 (line in Coconut source)
else:  #365 (line in Coconut source)
    @_coconut_tco  #365 (line in Coconut source)
    @_coconut_match_params('2 level, place, xs', {"level": 'Level', "place": 'Place', "xs": 'T.Any', "return": 'T.Any'})  #365 (line in Coconut source)
    def _distributed_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #365 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #365 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #365 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #365 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #365 (line in Coconut source)
        if not _coconut_match_check_15:  #367 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #367 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #367 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[1]  #367 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #367 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_115, Worn):  #367 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_temp_115 if _coconut_type(_coconut_match_temp_115) is Worn and _coconut.len(_coconut_match_temp_115) == 1 else _coconut_match_data_fields(_coconut_match_temp_115, Worn, 'Worn', 1)  #367 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_116  #367 (line in Coconut source)
                    if _coconut_match_temp_117 is not None:  #367 (line in Coconut source)
                        if not _coconut_match_kwargs:  #367 (line in Coconut source)
                            _coconut_match_check_15 = True  #367 (line in Coconut source)
            if _coconut_match_check_15:  #367 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #367 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(xs)  #367 (line in Coconut source)

        if not _coconut_match_check_15:  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #368 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("level" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #368 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[1]  #368 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #368 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_118, Nested):  #368 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_temp_118 if _coconut_type(_coconut_match_temp_118) is Nested and _coconut.len(_coconut_match_temp_118) == 1 else _coconut_match_data_fields(_coconut_match_temp_118, Nested, 'Nested', 1)  #368 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_119  #368 (line in Coconut source)
                    if _coconut_match_temp_120 is not None:  #368 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_120[0]  #368 (line in Coconut source)
                        if not _coconut_match_kwargs:  #368 (line in Coconut source)
                            _coconut_match_check_15 = True  #368 (line in Coconut source)
            if _coconut_match_check_15:  #368 (line in Coconut source)
                level = _coconut_match_set_name_level  #368 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #368 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #368 (line in Coconut source)

                return _coconut_tail_call_of(distributed)(level, tp, xs)  #368 (line in Coconut source)

        if not _coconut_match_check_15:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #369 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("level" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #369 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[1]  #369 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #369 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_121, Within):  #369 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_temp_121 if _coconut_type(_coconut_match_temp_121) is Within and _coconut.len(_coconut_match_temp_121) == 1 else _coconut_match_data_fields(_coconut_match_temp_121, Within, 'Within', 1)  #369 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_122  #369 (line in Coconut source)
                    if _coconut_match_temp_123 is not None:  #369 (line in Coconut source)
                        _coconut_match_set_name_place = _coconut_match_temp_123[0]  #369 (line in Coconut source)
                        if not _coconut_match_kwargs:  #369 (line in Coconut source)
                            _coconut_match_check_15 = True  #369 (line in Coconut source)
            if _coconut_match_check_15:  #369 (line in Coconut source)
                level = _coconut_match_set_name_level  #369 (line in Coconut source)
                place = _coconut_match_set_name_place  #369 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #369 (line in Coconut source)

                from prelude.Data.Distributive import distribute  #370 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(_coconut_partial(_distributed_in, level, place), distribute(xs))  #371 (line in Coconut source)

        if not _coconut_match_check_15:  #372 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #372 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("level" not in _coconut_match_kwargs):  #372 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #372 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[1]  #372 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_124, Plain):  #372 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_temp_124 if _coconut_type(_coconut_match_temp_124) is Plain and _coconut.len(_coconut_match_temp_124) == 1 else _coconut_match_data_fields(_coconut_match_temp_124, Plain, 'Plain', 1)  #372 (line in Coconut source)
                    if _coconut_match_temp_125 is not None:  #372 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_125[0]  #372 (line in Coconut source)
                        if not _coconut_match_kwargs:  #372 (line in Coconut source)
                            _coconut_match_check_15 = True  #372 (line in Coconut source)
            if _coconut_match_check_15:  #372 (line in Coconut source)
                level = _coconut_match_set_name_level  #372 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #372 (line in Coconut source)

                raise TypeError(  #373 (line in Coconut source)
                    f"there's no Distributive{level.letter.upper()} for a type with a field that's just {tp}")  #374 (line in Coconut source)






        if _coconut_match_check_15 is False:  #365 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _distributed_in', _coconut_match_args, _coconut_match_kwargs)  #365 (line in Coconut source)




@_coconut_tco  #381 (line in Coconut source)
def wrapped(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #381 (line in Coconut source)
    """mapped, for functions to or from what a record is with nothing worn, whose type can't define what to do."""  #382 (line in Coconut source)
    return _coconut_tail_call_of(type(x))(  #383 (line in Coconut source)
        *map(  #384 (line in Coconut source)
            _coconut_lambda_partial(_map_in, lambda _, y: func(y), lambda _, y: wrapped(func, y)),  #385 (line in Coconut source)
            _places(Level(1, "b"), type(x), ()),  #386 (line in Coconut source)
            _fields_of(x)))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapped)  #381 (line in Coconut source)


__all__ = [  #392 (line in Coconut source)
    "Bare",  #393 (line in Coconut source)
    "Wear",  #394 (line in Coconut source)
    "Level",  #395 (line in Coconut source)
    "Dict",  #396 (line in Coconut source)
    "mapped",  #397 (line in Coconut source)
    "with_types",  #398 (line in Coconut source)
    "traversed",  #399 (line in Coconut source)
    "produced",  #400 (line in Coconut source)
    "made",  #401 (line in Coconut source)
    "distributed",  #402 (line in Coconut source)
    "wrapped"]  #403 (line in Coconut source)
