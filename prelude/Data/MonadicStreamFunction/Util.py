#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd0ae823e

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/MonadicStreamFunction/Util.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.MonadicStreamFunction.Util: MSFs with a memory, and for looking at what
goes by. (See Data.MonadicStreamFunction.)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import getLine  #9 (line in Coconut source)
from prelude.base.io import putStrLn  #9 (line in Coconut source)
from prelude.base.show import show as _show  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.Core import arrM  #12 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import MSF  #13 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import AnyMSF  #13 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import asMSF  #13 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import feedback  #13 (line in Coconut source)


#: type MStream m a = MSF m () a
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #19 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    MStream = _coconut.TypeAliasType("MStream", 'MSF[_coconut_typevar_M_0, Unit, _coconut_typevar_A_0]', type_params=(_coconut_typevar_M_0, _coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    MStream = _coconut_type_alias('MStream', 'MSF[_coconut_typevar_M_0, Unit, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_M_0, _coconut_typevar_A_0,))  #19 (line in Coconut source)


#: type MSink m a = MSF m a ()
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    MSink = _coconut.TypeAliasType("MSink", 'MSF[_coconut_typevar_M_1, _coconut_typevar_A_1, Unit]', type_params=(_coconut_typevar_M_1, _coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    MSink = _coconut_type_alias('MSink', 'MSF[_coconut_typevar_M_1, _coconut_typevar_A_1, Unit]', _coconut.globals(), None, None, (_coconut_typevar_M_1, _coconut_typevar_A_1,))  #22 (line in Coconut source)



_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #25 (line in Coconut source)

@_coconut_tco  #29 (line in Coconut source)
def mapMaybeS(msf: AnyMSF[_coconut_typevar_M_2, _coconut_typevar_A_2, _coconut_typevar_B_0]) -> MSF[_coconut_typevar_M_2, Maybe[_coconut_typevar_A_2], Maybe[_coconut_typevar_B_0]]:  #25 (line in Coconut source)
    """
    mapMaybeS :: Monad m => MSF m a b -> MSF m (Maybe a) (Maybe b)
    -- only steps when there's an input
    """  #29 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #30 (line in Coconut source)
        if TYPE_CHECKING:  #30 (line in Coconut source)
            found = _coconut.typing.cast(_coconut.typing.Any, None)  #30 (line in Coconut source)
        else:  #30 (line in Coconut source)
            try: found = _coconut_lambda_locals_0['found'] if 'found' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #30 (line in Coconut source)
            except _coconut.NameError: pass  #30 (line in Coconut source)
        if TYPE_CHECKING:  #30 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((Just(y), mapMaybeS(after))) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #32 (line in Coconut source)
        else:  #30 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #30 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)
                if TYPE_CHECKING:  #30 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #30 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut.unmatched  #30 (line in Coconut source)
                    y = _coconut.unmatched  #32 (line in Coconut source)
                    after = _coconut.unmatched  #32 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #30 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #30 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #30 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_0[0]  #30 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_0[1]  #30 (line in Coconut source)
                if _coconut_match_kwargs:  #30 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)
                y = _coconut_match_set_name_y  #30 (line in Coconut source)
                after = _coconut_match_set_name_after  #30 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #30 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #30 (line in Coconut source)
                return (Just(y), mapMaybeS(after))  #32 (line in Coconut source)

        return _coconut_lambda_0  #30 (line in Coconut source)
    return _coconut_tail_call_of(MSF)(lambda found: (  #30 (line in Coconut source)
        fmap(  #31 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((Just(y), mapMaybeS(after))) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: found, ))))), asMSF(msf).unMSF(found.x))  #32 (line in Coconut source)
        if (isinstance)(found, Just) else pure((nothing, mapMaybeS(msf)))))  #34 (line in Coconut source)


# Side effects:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeS)  #25 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #41 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def withSideEffect(method: _coconut.typing.Callable[[_coconut_typevar_A_3], T.Any]) -> MSF[T.Any, _coconut_typevar_A_3, _coconut_typevar_A_3]:  #41 (line in Coconut source)
    """
    withSideEffect :: Monad m => (a -> m b) -> MSF m a a
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(arrM)(lambda x: (bind)(method(x), (lambda _: pure(x))))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSideEffect)  #41 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def withSideEffect_(method: T.Any) -> MSF[T.Any, T.Any, T.Any]:  #48 (line in Coconut source)
    """
    withSideEffect_ :: Monad m => m b -> MSF m a a
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(withSideEffect)(const(method))  #52 (line in Coconut source)


# Delays:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSideEffect_)  #48 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #58 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def iPre(start: _coconut_typevar_A_4) -> MSF[T.Any, _coconut_typevar_A_4, _coconut_typevar_A_4]:  #58 (line in Coconut source)
    """
    iPre :: Monad m => a -> MSF m a a
    -- each input comes out one step later, after start
    """  #62 (line in Coconut source)
    if TYPE_CHECKING:  #63 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((before, x)) for [x, before] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #63 (line in Coconut source)
    else:  #63 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #63 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #63 (line in Coconut source)
                _coconut_match_set_name_before = _coconut.unmatched  #63 (line in Coconut source)
                x = _coconut.unmatched  #63 (line in Coconut source)
                before = _coconut.unmatched  #63 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #63 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, before))', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #63 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #63 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, before))', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #63 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_match_temp_1[1]  #63 (line in Coconut source)
            if _coconut_match_kwargs:  #63 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, before))', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)
            x = _coconut_match_set_name_x  #63 (line in Coconut source)
            before = _coconut_match_set_name_before  #63 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #63 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, before))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)
            return (before, x)  #63 (line in Coconut source)

    return _coconut_tail_call_of(feedback)(start, ((lambda _coconut_lambda_arg_0: ([((before, x)) for [x, before] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iPre)  #58 (line in Coconut source)


_coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def iPost(start: _coconut_typevar_B_1, msf: AnyMSF[_coconut_typevar_M_3, _coconut_typevar_A_5, _coconut_typevar_B_1]) -> MSF[_coconut_typevar_M_3, _coconut_typevar_A_5, _coconut_typevar_B_1]:  #66 (line in Coconut source)
    """
    iPost :: Monad m => b -> MSF m a b -> MSF m a b
    -- with another first output
    """  #70 (line in Coconut source)
    if TYPE_CHECKING:  #71 (line in Coconut source)
        _coconut_lambda_2 = (  #72 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #71 (line in Coconut source)
            (first.x if (isinstance)(first, Just) else y), nothing)) for  #72 (line in Coconut source)
            [y, first] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #71 (line in Coconut source)
    else:  #71 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #71 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #71 (line in Coconut source)
                _coconut_match_set_name_first = _coconut.unmatched  #71 (line in Coconut source)
                y = _coconut.unmatched  #71 (line in Coconut source)
                first = _coconut.unmatched  #71 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #71 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, first))', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #71 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #71 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, first))', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_2[0]  #71 (line in Coconut source)
            _coconut_match_set_name_first = _coconut_match_temp_2[1]  #71 (line in Coconut source)
            if _coconut_match_kwargs:  #71 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, first))', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)
            y = _coconut_match_set_name_y  #71 (line in Coconut source)
            first = _coconut_match_set_name_first  #71 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #71 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, first))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #71 (line in Coconut source)
            return ((first.x if (isinstance)(first, Just) else y), nothing)  #72 (line in Coconut source)

    return _coconut_tail_call_of(asMSF(msf).__andThen__)(feedback(Just(start), ((lambda _coconut_lambda_arg_0: ([((  #71 (line in Coconut source)
        (first.x if (isinstance)(first, Just) else y), nothing)) for  #72 (line in Coconut source)
        [y, first] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iPost)  #66 (line in Coconut source)


_coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def next(start: _coconut_typevar_B_2, msf: AnyMSF[_coconut_typevar_M_4, _coconut_typevar_A_6, _coconut_typevar_B_2]) -> MSF[_coconut_typevar_M_4, _coconut_typevar_A_6, _coconut_typevar_B_2]:  #76 (line in Coconut source)
    """
    next :: Monad m => b -> MSF m a b -> MSF m a b
    -- its outputs come one step later, after start
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(asMSF(msf).__andThen__)(iPre(start))  #81 (line in Coconut source)


#: fifo :: Monad m => MSF m [a] (Maybe a)
#: -- gives out what it's given one by one
if not TYPE_CHECKING: _coconut_lazy_annotate_def(next)  #76 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    _coconut_lambda_3 = (  #87 (line in Coconut source)
        lambda _coconut_lambda_arg_0: ([((  #86 (line in Coconut source)
        (nothing, ()) if not (*held, *xs)  #87 (line in Coconut source)
        else (Just((*held, *xs)[0]), (*held, *xs)[1:]))) for  #88 (line in Coconut source)
        [xs, held] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #86 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut.unmatched  #86 (line in Coconut source)
            _coconut_match_set_name_held = _coconut.unmatched  #86 (line in Coconut source)
            xs = _coconut.unmatched  #86 (line in Coconut source)
            held = _coconut.unmatched  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((xs, held))', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_args[0]  #86 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((xs, held))', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)
        _coconut_match_set_name_xs = _coconut_match_temp_3[0]  #86 (line in Coconut source)
        _coconut_match_set_name_held = _coconut_match_temp_3[1]  #86 (line in Coconut source)
        if _coconut_match_kwargs:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((xs, held))', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)
        xs = _coconut_match_set_name_xs  #86 (line in Coconut source)
        held = _coconut_match_set_name_held  #86 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #86 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((xs, held))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)
        return ((nothing, ()) if not (*held, *xs)  #87 (line in Coconut source)
            else (Just((*held, *xs)[0]), (*held, *xs)[1:]))  #88 (line in Coconut source)

fifo: MSF[T.Any, _coconut.typing.Sequence[T.Any], Maybe[T.Any]] = feedback((), ((lambda _coconut_lambda_arg_0: ([((  #86 (line in Coconut source)
    (nothing, ()) if not (*held, *xs)  #87 (line in Coconut source)
    else (Just((*held, *xs)[0]), (*held, *xs)[1:]))) for  #88 (line in Coconut source)
    [xs, held] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)


# Folding:


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def accumulateWith(func: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_S_0], _coconut_typevar_S_0], start: _coconut_typevar_S_0) -> MSF[T.Any, _coconut_typevar_A_7, _coconut_typevar_S_0]:  #95 (line in Coconut source)
    """
    accumulateWith :: Monad m => (a -> s -> s) -> s -> MSF m a s
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(mealy)(lambda x, s: ((lambda after: (after, after)))(func(x, s)), start)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumulateWith)  #95 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def mealy(func: _coconut.typing.Callable[[_coconut_typevar_A_8, _coconut_typevar_S_1], (_coconut.typing.Tuple[_coconut_typevar_B_3, _coconut_typevar_S_1])], start: _coconut_typevar_S_1) -> MSF[T.Any, _coconut_typevar_A_8, _coconut_typevar_B_3]:  #102 (line in Coconut source)
    """
    mealy :: Monad m => (a -> s -> (b, s)) -> s -> MSF m a b
    -- a Mealy machine, from its transitions and its first state
    """  #106 (line in Coconut source)
    if TYPE_CHECKING:  #107 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(func(x, s)) for [x, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #107 (line in Coconut source)
    else:  #107 (line in Coconut source)
        @_coconut_tco  #107 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #107 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #107 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #107 (line in Coconut source)
                x = _coconut.unmatched  #107 (line in Coconut source)
                s = _coconut.unmatched  #107 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #107 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, s))', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #107 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #107 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, s))', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #107 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_4[1]  #107 (line in Coconut source)
            if _coconut_match_kwargs:  #107 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, s))', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)
            x = _coconut_match_set_name_x  #107 (line in Coconut source)
            s = _coconut_match_set_name_s  #107 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #107 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)
            return _coconut_tail_call_of(func)(x, s)  #107 (line in Coconut source)

    return _coconut_tail_call_of(feedback)(start, ((lambda _coconut_lambda_arg_0: ([(func(x, s)) for [x, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4))  #107 (line in Coconut source)


#: count :: (Num n, Monad m) => MSF m a n
#: -- how many inputs there have been
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mealy)  #102 (line in Coconut source)


count: MSF[T.Any, T.Any, int] = accumulateWith(lambda _, n: n + 1, 0)  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def sumFrom(start: _coconut_typevar_A_9) -> MSF[T.Any, _coconut_typevar_A_9, _coconut_typevar_A_9]:  #115 (line in Coconut source)
    """
    sumFrom :: (VectorSpace v s, Monad m) => v -> MSF m v v
    -- for anything with +
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(accumulateWith)(lambda x, total: T.cast(T.Any, total) + x, start)  #120 (line in Coconut source)


#: sumS :: (VectorSpace v s, Monad m) => MSF m v v
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumFrom)  #115 (line in Coconut source)


sumS: MSF[T.Any, T.Any, T.Any] = sumFrom(0)  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def mappendFrom(start: _coconut_typevar_A_10) -> MSF[T.Any, _coconut_typevar_A_10, _coconut_typevar_A_10]:  #127 (line in Coconut source)
    """
    mappendFrom :: (Monoid n, Monad m) => n -> MSF m n n
    -- as in Haskell, the newest is on the left
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(accumulateWith)(mappend, start)  #132 (line in Coconut source)


#: mappendS :: (Monoid n, Monad m) => MSF m n n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mappendFrom)  #127 (line in Coconut source)


mappendS: MSF[T.Any, T.Any, T.Any] = mappendFrom(mempty)  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)


# Generating:


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #142 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def unfold(func: _coconut.typing.Callable[[_coconut_typevar_S_2], (_coconut.typing.Tuple[_coconut_typevar_B_4, _coconut_typevar_S_2])], start: _coconut_typevar_S_2) -> MSF[T.Any, T.Any, _coconut_typevar_B_4]:  #142 (line in Coconut source)
    """
    unfold :: Monad m => (a -> (b, a)) -> a -> MSF m () b
    """  #145 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(func(s)) for [_coconut_wildcard, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #146 (line in Coconut source)
    else:  #146 (line in Coconut source)
        @_coconut_tco  #146 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #146 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #146 (line in Coconut source)
                s = _coconut.unmatched  #146 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #146 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, s))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #146 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #146 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, s))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_5[1]  #146 (line in Coconut source)
            if _coconut_match_kwargs:  #146 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, s))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
            s = _coconut_match_set_name_s  #146 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #146 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)
            return _coconut_tail_call_of(func)(s)  #146 (line in Coconut source)

    return _coconut_tail_call_of(feedback)(start, ((lambda _coconut_lambda_arg_0: ([(func(s)) for [_coconut_wildcard, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #142 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def repeatedly(func: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_A_11], start: _coconut_typevar_A_11) -> MSF[T.Any, T.Any, _coconut_typevar_A_11]:  #149 (line in Coconut source)
    """
    repeatedly :: Monad m => (a -> a) -> a -> MSF m () a
    -- func of start, func of that, and so on
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_base_compose(func, ((lambda x: (x, x)), 0, False)), start)  #154 (line in Coconut source)


# Debugging:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatedly)  #149 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def trace(msg: str) -> MSF[T.Any, T.Any, T.Any]:  #160 (line in Coconut source)
    """
    trace :: Show a => String -> MSF IO a a
    -- prints each input, after msg
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(traceWith)(putStrLn, msg)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trace)  #160 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def traceWith(method: _coconut.typing.Callable[[str], T.Any], msg: str) -> MSF[T.Any, T.Any, T.Any]:  #168 (line in Coconut source)
    """
    traceWith :: (Monad m, Show a) => (String -> m ()) -> String -> MSF m a a
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(withSideEffect)(lambda x: method(msg + _show(x)))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceWith)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def traceWhen(  #175 (line in Coconut source)
    cond: _coconut.typing.Callable[[T.Any], T.Any],  #176 (line in Coconut source)
    method: _coconut.typing.Callable[[str], T.Any],  #177 (line in Coconut source)
    msg: str  #178 (line in Coconut source)
    ) -> MSF[T.Any, T.Any, T.Any]:  #179 (line in Coconut source)
    """
    traceWhen :: (Monad m, Show a) => (a -> Bool) -> (String -> m ()) -> String -> MSF m a a
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(withSideEffect)(lambda x: method(msg + _show(x)) if cond(x) else pure(()))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traceWhen)  #175 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def pauseOn(cond: _coconut.typing.Callable[[T.Any], T.Any], msg: str) -> MSF[T.Any, T.Any, T.Any]:  #186 (line in Coconut source)
    """
    pauseOn :: Show a => (a -> Bool) -> String -> MSF IO a a
    -- waits for the Enter key
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(traceWhen)(cond, _paused, msg)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pauseOn)  #186 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _paused(text: str) -> IO[str]:  #194 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(putStrLn(_show(text)), getLine)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paused)  #194 (line in Coconut source)


__all__ = [  #197 (line in Coconut source)
    "MStream",  #198 (line in Coconut source)
    "MSink",  #199 (line in Coconut source)
    "mapMaybeS",  #200 (line in Coconut source)
    "withSideEffect",  #201 (line in Coconut source)
    "withSideEffect_",  #202 (line in Coconut source)
    "iPre",  #203 (line in Coconut source)
    "iPost",  #204 (line in Coconut source)
    "next",  #205 (line in Coconut source)
    "fifo",  #206 (line in Coconut source)
    "count",  #207 (line in Coconut source)
    "sumS",  #208 (line in Coconut source)
    "sumFrom",  #209 (line in Coconut source)
    "mappendS",  #210 (line in Coconut source)
    "mappendFrom",  #211 (line in Coconut source)
    "accumulateWith",  #212 (line in Coconut source)
    "mealy",  #213 (line in Coconut source)
    "unfold",  #214 (line in Coconut source)
    "repeatedly",  #215 (line in Coconut source)
    "trace",  #216 (line in Coconut source)
    "traceWith",  #217 (line in Coconut source)
    "traceWhen",  #218 (line in Coconut source)
    "pauseOn"]  #219 (line in Coconut source)
