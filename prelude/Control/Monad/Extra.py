#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbd583c6

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Control/Monad/Extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Extra (the extra package): loops, conditions, and list
functions whose conditions are themselves actions.

    whenM(doesFileExist(path), removeFile(path))
    loopM(n => pure(Left(n - 1) if n > 0 else Right("done")), 10**6)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import asTypeOf  #11 (line in Coconut source)
from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.classes import void  #11 (line in Coconut source)
from prelude.base.classes import empty  #11 (line in Coconut source)
from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.base.classes import mempty  #11 (line in Coconut source)
from prelude.base.classes import Pure  #11 (line in Coconut source)
from prelude.base.foldable import foldlM  #22 (line in Coconut source)
from prelude.base.foldable import mapM  #22 (line in Coconut source)
from prelude.base.foldable import toList  #22 (line in Coconut source)
from prelude.base.foldable import _push  #22 (line in Coconut source)
from prelude.base.foldable import _pushed  #22 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.types import either  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Control.Monad")  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Control.Monad import *  # NOQA (re-exported)  #24 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #24 (line in Coconut source)
import prelude.Control.Monad as _Monad  #25 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #26 (line in Coconut source)


# Loops:


@_coconut_tco  #32 (line in Coconut source)
def loop(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> T.Any:  #32 (line in Coconut source)
    """
    loop :: (a -> Either a b) -> a -> b
    -- calls func on its own results until it gives a Right
    """  #36 (line in Coconut source)
    while True:  #32 (line in Coconut source)
        _coconut_case_match_to_0 = func(x)  #36 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        if TYPE_CHECKING:  #38 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #38 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #38 (line in Coconut source)
            y = _coconut_sentinel  #38 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #38 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #38 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_0[0]  #38 (line in Coconut source)
                _coconut_case_match_check_0 = True  #38 (line in Coconut source)
        if _coconut_case_match_check_0:  #38 (line in Coconut source)
            y = _coconut_match_set_name_y  #38 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #38 (line in Coconut source)
            try:  #38 (line in Coconut source)
                _coconut_tre_check_0 = loop is _coconut_recursive_func_0  #38 (line in Coconut source)
            except _coconut.NameError:  #38 (line in Coconut source)
                _coconut_tre_check_0 = False  #38 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #38 (line in Coconut source)
                (func, x,) = (func, y,)  #38 (line in Coconut source)
                continue  #38 (line in Coconut source)
            else:  #38 (line in Coconut source)
                return _coconut_tail_call_of(loop)(func, y)  #38 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #39 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #39 (line in Coconut source)
                y = _coconut_sentinel  #39 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #39 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #39 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1[0]  #39 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_case_match_check_0:  #39 (line in Coconut source)
                y = _coconut_match_set_name_y  #39 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #39 (line in Coconut source)
                return y  #39 (line in Coconut source)


        #: the monads with at most one result that's already there, which loopM can look at without a bind
        if _coconut_case_match_check_0 is False:  #37 (line in Coconut source)
            if TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #37 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #37 (line in Coconut source)
                    _coconut.match_already_handled()  #37 (line in Coconut source)
                else:  #37 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #37 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #37 (line in Coconut source)

        raise _coconut_MatchError('match func(x):', _coconut_case_match_to_0)  #37 (line in Coconut source)
        return None  #32 (line in Coconut source)

_coconut_recursive_func_0 = loop  #32 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(loop)  #32 (line in Coconut source)


_strict: T.Any = (Just, Right, Identity, Pure)  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def _looped(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #46 (line in Coconut source)

        _coconut_case_m_0 = m  #48 (line in Coconut source)
        if (isinstance)(_coconut_case_m_0, _strict) and (isinstance)(_coconut_case_m_0[0], Left):  #51 (line in Coconut source)
            return _looped(func, (asTypeOf)(func(_coconut_case_m_0[0].x), _coconut_case_m_0))  #52 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_strict, _coconut.typing.cast(_strict, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #53 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_0):  #53 (line in Coconut source)
            _coconut_case_m_1 = m  #53 (line in Coconut source)
            return (fmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), _coconut_case_m_1)  #53 (line in Coconut source)
        return (bind)(m, _coconut_lambda_partial(either, lambda x: loopM(func, x), pure))  #54 (line in Coconut source)


else:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    @_coconut_match_params('0 func, m', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "m": 'T.Any', "return": 'T.Any'})  #46 (line in Coconut source)
    def _looped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #46 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #46 (line in Coconut source)
        while True:  #46 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
            if not _coconut_match_check_0:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #48 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #48 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_2  #48 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_3  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_0 = True  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    func = _coconut_match_set_name_func  #48 (line in Coconut source)
                    m = _coconut_match_set_name_m  #48 (line in Coconut source)
                    if (isinstance)(m, _strict) and (isinstance)(m[0], Left):  #51 (line in Coconut source)

                        try:  #52 (line in Coconut source)
                            _coconut_tre_check_0 = _looped is _coconut_recursive_func_1  #52 (line in Coconut source)
                        except _coconut.NameError:  #52 (line in Coconut source)
                            _coconut_tre_check_0 = False  #52 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #52 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func,  #48 (line in Coconut source)
                                (asTypeOf)(func(m[0].x), m))  #52 (line in Coconut source)
                            continue  #48 (line in Coconut source)
                        else:  #52 (line in Coconut source)
                            return _coconut_tail_call_of(_looped)(func, (asTypeOf)(func(m[0].x), m))  #52 (line in Coconut source)

                    else:  #51 (line in Coconut source)
                        _coconut_match_check_0 = False  #48 (line in Coconut source)

            if not _coconut_match_check_0:  #53 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #53 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #53 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_4  #53 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, _strict):  #53 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_5  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    func = _coconut_match_set_name_func  #53 (line in Coconut source)
                    m = _coconut_match_set_name_m  #53 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), m)  #53 (line in Coconut source)

            if not _coconut_match_check_0:  #54 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #54 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #54 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_6  #54 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_7  #54 (line in Coconut source)
                    if not _coconut_match_kwargs:  #54 (line in Coconut source)
                        _coconut_match_check_0 = True  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    func = _coconut_match_set_name_func  #54 (line in Coconut source)
                    m = _coconut_match_set_name_m  #54 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(m, _coconut_lambda_partial(either, lambda x: loopM(func, x), pure))  #54 (line in Coconut source)



            if _coconut_match_check_0 is False:  #46 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _looped', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)
            return None  #46 (line in Coconut source)

    _coconut_recursive_func_1 = _looped  #46 (line in Coconut source)



@_coconut_tco  #57 (line in Coconut source)
def loopM(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #57 (line in Coconut source)
    """
    loopM :: Monad m => (a -> m (Either a b)) -> a -> m b
    -- loop, but func gives an action; it takes constant stack space in
    --  Maybe, Either, Identity, IO, State, Reader, and STM
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(_looped)(func, func(x))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loopM)  #57 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _fold_until(  #66 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #67 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #68 (line in Coconut source)
    start: T.Any,  #69 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any]  #70 (line in Coconut source)
    ) -> T.Any:  #71 (line in Coconut source)
    """Folds xs with step, which gives Left of a new accumulator, or Right of a result to stop at."""  #72 (line in Coconut source)
    _coconut_where_items_0 = tuple(toList(xs))  #74 (line in Coconut source)

    @_coconut_tco  #76 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #76 (line in Coconut source)
    def _coconut_where_go_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_sentinel  #76 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #76 (line in Coconut source)
            i = _coconut_sentinel  #76 (line in Coconut source)
            acc = _coconut_sentinel  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('def go((i, acc))', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_args[0]  #76 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('def go((i, acc))', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)
        _coconut_match_set_name_i = _coconut_match_temp_8[0]  #76 (line in Coconut source)
        _coconut_match_set_name_acc = _coconut_match_temp_8[1]  #76 (line in Coconut source)
        if _coconut_match_kwargs:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('def go((i, acc))', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)
        i = _coconut_match_set_name_i  #76 (line in Coconut source)
        acc = _coconut_match_set_name_acc  #76 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #76 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def go((i, acc))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)

        if i < len(_coconut_where_items_0):  #78 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(_coconut_lambda_partial(either, lambda new: Left((i + 1, new)), Right), step(acc, _coconut_where_items_0[i]))  #77 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Right, done(acc))  #79 (line in Coconut source)


    if TYPE_CHECKING:  #76 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_go_0)  # type: ignore  #76 (line in Coconut source)
        def _coconut_where_go_0(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #76 (line in Coconut source)


    return _coconut_tail_call_of(loopM)(_coconut_where_go_0, (0, start))  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_until)  #66 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def whileM(m: T.Any) -> T.Any:  #83 (line in Coconut source)
    """
    whileM :: Monad m => m Bool -> m ()
    -- runs m until it gives False
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda _: (fmap)(lambda again: Left(()) if again else Right(()), m), ())  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileM)  #83 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def whileJustM(m: T.Any) -> T.Any:  #91 (line in Coconut source)
    """
    whileJustM :: (Monad m, Monoid a) => m (Maybe a) -> m a
    -- runs m until it gives Nothing, combining what it gives before that
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda acc: (fmap)(_coconut_lambda_partial(maybe, Right(acc), lambda x: Left((mappend)(acc, x))), m), mempty)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileJustM)  #91 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def untilJustM(m: T.Any) -> T.Any:  #99 (line in Coconut source)
    """
    untilJustM :: Monad m => m (Maybe a) -> m a
    -- runs m until it gives a Just
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda _: (fmap)(_coconut_partial(maybe, Left(()), Right), m), ())  #104 (line in Coconut source)


# Conditions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilJustM)  #99 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def whenJust(m: Maybe, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #110 (line in Coconut source)
    """
    whenJust :: Applicative m => Maybe a -> (a -> m ()) -> m ()
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(pure(()), func, m)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenJust)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def whenJustM(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #117 (line in Coconut source)
    """
    whenJustM :: Monad m => m (Maybe a) -> (a -> m ()) -> m ()
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: whenJust(x, func)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenJustM)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def pureIf(cond: bool, x: T.Any) -> T.Any:  #124 (line in Coconut source)
    """
    pureIf :: Alternative m => Bool -> a -> m a
    """  #127 (line in Coconut source)
    if cond:  #128 (line in Coconut source)
        return _coconut_tail_call_of(pure)(x)  #128 (line in Coconut source)
    return empty  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pureIf)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def whenMaybe(cond: bool, m: T.Any) -> T.Any:  #131 (line in Coconut source)
    """
    whenMaybe :: Applicative m => Bool -> m a -> m (Maybe a)
    """  #134 (line in Coconut source)
    if cond:  #135 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Just, m)  #135 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenMaybe)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def whenMaybeM(cond: T.Any, m: T.Any) -> T.Any:  #138 (line in Coconut source)
    """
    whenMaybeM :: Monad m => m Bool -> m a -> m (Maybe a)
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of((bind))(cond, (lambda c: whenMaybe(c, m)))  #142 (line in Coconut source)


#: unit :: m () -> m ()
#: -- the identity function, to say that an action gives ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenMaybeM)  #138 (line in Coconut source)


unit = ident  #147 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def maybeM(default: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #150 (line in Coconut source)
    """
    maybeM :: Monad m => m b -> (a -> m b) -> m (Maybe a) -> m b
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, _coconut_partial(maybe, default, func))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeM)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def fromMaybeM(default: T.Any, m: T.Any) -> T.Any:  #157 (line in Coconut source)
    """
    fromMaybeM :: Monad m => m a -> m (Maybe a) -> m a
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(maybeM)(default, pure, m)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMaybeM)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def eitherM(left: _coconut.typing.Callable[[T.Any], T.Any], right: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #164 (line in Coconut source)
    """
    eitherM :: Monad m => (a -> m c) -> (b -> m c) -> m (Either a b) -> m c
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, _coconut_partial(either, left, right))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherM)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def guarded(pred: _coconut.typing.Callable[[T.Any], bool], x: T.Any) -> T.Any:  #171 (line in Coconut source)
    """
    guarded :: Alternative m => (a -> Bool) -> a -> m a
    -- pure(x) if it satisfies pred, and empty otherwise
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(pureIf)(pred(x), x)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guarded)  #171 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def guardedA(pred: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #179 (line in Coconut source)
    """
    guardedA :: (Functor f, Alternative m) => (a -> f Bool) -> a -> f (m a)
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda cond: pureIf(cond, x), pred(x))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guardedA)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def whenM(cond: T.Any, m: T.Any) -> T.Any:  #186 (line in Coconut source)
    """
    whenM :: Monad m => m Bool -> m () -> m ()
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(ifM)(cond, m, pure(()))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenM)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def unlessM(cond: T.Any, m: T.Any) -> T.Any:  #193 (line in Coconut source)
    """
    unlessM :: Monad m => m Bool -> m () -> m ()
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(ifM)(cond, pure(()), m)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlessM)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def ifM(cond: T.Any, m1: T.Any, m2: T.Any) -> T.Any:  #200 (line in Coconut source)
    """
    ifM :: Monad m => m Bool -> m a -> m a -> m a
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of((bind))(cond, (lambda c: m1 if c else m2))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifM)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def notM(m: T.Any) -> T.Any:  #207 (line in Coconut source)
    """
    notM :: Functor m => m Bool -> m Bool
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of((fmap))((_coconut.operator.not_), m)  #211 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(notM)  #207 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _coconut_op_U7c_U7c_U5e(m1: T.Any, m2: T.Any) -> T.Any:  #218 (line in Coconut source)
    """
    (||^) :: Monad m => m Bool -> m Bool -> m Bool
    -- only runs m2 if m1 gives False
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(ifM)(m1, pure(True), m2)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U5e)  #218 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def _coconut_op_U26_U26_U5e(m1: T.Any, m2: T.Any) -> T.Any:  #226 (line in Coconut source)
    """
    (&&^) :: Monad m => m Bool -> m Bool -> m Bool
    -- only runs m2 if m1 gives True
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(ifM)(m1, m2, pure(False))  #231 (line in Coconut source)


# Lists:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U26_U5e)  #226 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def anyM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #237 (line in Coconut source)
    """
    anyM :: Monad m => (a -> m Bool) -> [a] -> m Bool
    -- stops at the first True
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(_fold_until)(  #242 (line in Coconut source)
        lambda _, x: (fmap)(lambda ok: Right(True) if ok else Left(()), pred(x)),  #243 (line in Coconut source)
        lambda _: pure(False), (),  #244 (line in Coconut source)
        xs)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyM)  #237 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def allM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #250 (line in Coconut source)
    """
    allM :: Monad m => (a -> m Bool) -> [a] -> m Bool
    -- stops at the first False
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(_fold_until)(  #255 (line in Coconut source)
        lambda _, x: (fmap)(lambda ok: Left(()) if ok else Right(False), pred(x)),  #256 (line in Coconut source)
        lambda _: pure(True), (),  #257 (line in Coconut source)
        xs)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allM)  #250 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def orM(ms: _coconut.typing.Iterable[T.Any]) -> T.Any:  #263 (line in Coconut source)
    """
    orM :: Monad m => [m Bool] -> m Bool
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(anyM)(ident, ms)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orM)  #263 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def andM(ms: _coconut.typing.Iterable[T.Any]) -> T.Any:  #270 (line in Coconut source)
    """
    andM :: Monad m => [m Bool] -> m Bool
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(allM)(ident, ms)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(andM)  #270 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def findM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #277 (line in Coconut source)
    """
    findM :: Monad m => (a -> m Bool) -> [a] -> m (Maybe a)
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(firstJustM)(lambda x: (fmap)(lambda ok: Just(x) if ok else nothing, pred(x)), xs)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findM)  #277 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def firstJustM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #284 (line in Coconut source)
    """
    firstJustM :: Monad m => (a -> m (Maybe b)) -> [a] -> m (Maybe b)
    -- stops at the first Just
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(_fold_until)(  #289 (line in Coconut source)
        lambda _, x: (fmap)(lambda m: Right(m) if (isinstance)(m, Just) else Left(()), func(x)),  #290 (line in Coconut source)
        lambda _: pure(nothing), (),  #291 (line in Coconut source)
        xs)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstJustM)  #284 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def partitionM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #297 (line in Coconut source)
    """
    partitionM :: Monad m => (a -> m Bool) -> [a] -> m ([a], [a])
    """  #300 (line in Coconut source)
    @_coconut_tco  #301 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0, x')  #301 (line in Coconut source)
    def _coconut_where_step_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #301 (line in Coconut source)
        if TYPE_CHECKING:  #304 (line in Coconut source)
            _coconut_match_set_name_yes = _coconut_sentinel  #304 (line in Coconut source)
            _coconut_match_set_name_no = _coconut_sentinel  #304 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #304 (line in Coconut source)
            yes = _coconut_sentinel  #304 (line in Coconut source)
            no = _coconut_sentinel  #304 (line in Coconut source)
            x = _coconut_sentinel  #304 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #304 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #304 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs))):  #304 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((yes, no), x)', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_args[0]  #304 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #304 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #304 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((yes, no), x)', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)
        _coconut_match_set_name_yes = _coconut_match_temp_9[0]  #304 (line in Coconut source)
        _coconut_match_set_name_no = _coconut_match_temp_9[1]  #304 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_10  #304 (line in Coconut source)
        if _coconut_match_kwargs:  #304 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((yes, no), x)', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)
        yes = _coconut_match_set_name_yes  #304 (line in Coconut source)
        no = _coconut_match_set_name_no  #304 (line in Coconut source)
        x = _coconut_match_set_name_x  #304 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #304 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((yes, no), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #304 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(  #304 (line in Coconut source)
            lambda ok: (_push(yes, x), no) if ok else (yes, _push(no, x)),  #305 (line in Coconut source)
            pred(x))  #304 (line in Coconut source)


    if TYPE_CHECKING:  #304 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_0)  # type: ignore  #304 (line in Coconut source)
        def _coconut_where_step_0(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #304 (line in Coconut source)


    if TYPE_CHECKING:  #301 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((_pushed(yes), _pushed(no))) for [yes, no] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #302 (line in Coconut source)
    else:  #301 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #301 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #301 (line in Coconut source)
            if TYPE_CHECKING:  #301 (line in Coconut source)
                _coconut_match_set_name_yes = _coconut_sentinel  #301 (line in Coconut source)
                _coconut_match_set_name_no = _coconut_sentinel  #301 (line in Coconut source)
                yes = _coconut_sentinel  #301 (line in Coconut source)
                no = _coconut_sentinel  #301 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #302 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #301 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #301 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((yes, no))', _coconut_match_args, _coconut_match_kwargs)  #301 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_args[0]  #301 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #301 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((yes, no))', _coconut_match_args, _coconut_match_kwargs)  #301 (line in Coconut source)
            _coconut_match_set_name_yes = _coconut_match_temp_11[0]  #301 (line in Coconut source)
            _coconut_match_set_name_no = _coconut_match_temp_11[1]  #301 (line in Coconut source)
            if _coconut_match_kwargs:  #301 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((yes, no))', _coconut_match_args, _coconut_match_kwargs)  #301 (line in Coconut source)
            yes = _coconut_match_set_name_yes  #301 (line in Coconut source)
            no = _coconut_match_set_name_no  #301 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #301 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((yes, no))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #301 (line in Coconut source)
            return (_pushed(yes), _pushed(no))  #302 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(  #301 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((_pushed(yes), _pushed(no))) for [yes, no] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #302 (line in Coconut source)
        foldlM(_coconut_where_step_0, ((), ()), xs))  #301 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionM)  #297 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def concatMapM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #309 (line in Coconut source)
    """
    concatMapM :: Monad m => (a -> m [b]) -> [a] -> m [b]
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_base_compose(flatten, (list, 0, False)), mapM(func, list(xs)))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMapM)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def concatForM(xs: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #316 (line in Coconut source)
    """
    concatForM :: Monad m => [a] -> (a -> m [b]) -> m [b]
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(concatMapM)(func, xs)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatForM)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def mconcatMapM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #323 (line in Coconut source)
    """
    mconcatMapM :: (Monad m, Monoid b) => (a -> m b) -> [a] -> m b
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(foldlM)(lambda acc, x: (fmap)(lambda y: (mappend)(acc, y), func(x)), mempty, xs)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcatMapM)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def mapMaybeM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #330 (line in Coconut source)
    """
    mapMaybeM :: Monad m => (a -> m (Maybe b)) -> [a] -> m [b]
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda ys: [y.x for y in ys if (isinstance)(y, Just)], mapM(func, list(xs)))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeM)  #330 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def fold1M(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #337 (line in Coconut source)
    """
    fold1M :: Monad m => (a -> a -> m a) -> [a] -> m a
    """  #340 (line in Coconut source)
    _coconut_where_items_1 = tuple(xs)  #342 (line in Coconut source)


    return _coconut_tail_call_of(foldlM)(func, _coconut_where_items_1[0], _coconut_where_items_1[1:])  #341 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold1M)  #337 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def fold1M_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #345 (line in Coconut source)
    """
    fold1M_ :: Monad m => (a -> a -> m a) -> [a] -> m ()
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of((void))(fold1M(func, xs))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold1M_)  #345 (line in Coconut source)


__all__ = [  #352 (line in Coconut source)
    "loop",  #353 (line in Coconut source)
    "loopM",  #354 (line in Coconut source)
    "whileM",  #355 (line in Coconut source)
    "whileJustM",  #356 (line in Coconut source)
    "untilJustM",  #357 (line in Coconut source)
    "whenJust",  #358 (line in Coconut source)
    "whenJustM",  #359 (line in Coconut source)
    "pureIf",  #360 (line in Coconut source)
    "whenMaybe",  #361 (line in Coconut source)
    "whenMaybeM",  #362 (line in Coconut source)
    "unit",  #363 (line in Coconut source)
    "maybeM",  #364 (line in Coconut source)
    "fromMaybeM",  #365 (line in Coconut source)
    "eitherM",  #366 (line in Coconut source)
    "guarded",  #367 (line in Coconut source)
    "guardedA",  #368 (line in Coconut source)
    "whenM",  #369 (line in Coconut source)
    "unlessM",  #370 (line in Coconut source)
    "ifM",  #371 (line in Coconut source)
    "notM",  #372 (line in Coconut source)
    "anyM",  #373 (line in Coconut source)
    "allM",  #374 (line in Coconut source)
    "orM",  #375 (line in Coconut source)
    "andM",  #376 (line in Coconut source)
    "findM",  #377 (line in Coconut source)
    "firstJustM",  #378 (line in Coconut source)
    "partitionM",  #379 (line in Coconut source)
    "concatMapM",  #380 (line in Coconut source)
    "concatForM",  #381 (line in Coconut source)
    "mconcatMapM",  #382 (line in Coconut source)
    "mapMaybeM",  #383 (line in Coconut source)
    "fold1M",  #384 (line in Coconut source)
    "fold1M_", "_coconut_op_U7c_U7c_U5e", "_coconut_op_U26_U26_U5e"]  #385 (line in Coconut source)
__all__.extend(_Monad.__all__)  # NOQA (re-exported; pyright reads this form)  #389 (line in Coconut source)
