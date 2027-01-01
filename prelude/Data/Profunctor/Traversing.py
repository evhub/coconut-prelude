#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc8186f28

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Profunctor/Traversing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Profunctor.Traversing (the profunctors package): profunctors that go
through any Traversable, and the cofree and free ones.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import liftA2  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)

from prelude.base.newtype import Wrapper  #10 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #11 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #12 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #13 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #14 (line in Coconut source)
from prelude.Data.Profunctor import traverseP  #14 (line in Coconut source)
from prelude.Data.Profunctor import wander  #14 (line in Coconut source)
from prelude.Data.Profunctor.Internal import Rmapped  #15 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.base.types import either  #16 (line in Coconut source)

_swap_either = _coconut_partial(either, Right, Left)  #18 (line in Coconut source)


# (each of these is a class's method by way of wander, for a new Traversing
#  profunctor's instances of its superclasses)


@_coconut_tco  #25 (line in Coconut source)
def dimapWandering(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #25 (line in Coconut source)
    """
    dimapWandering :: Traversing p => (a' -> a) -> (b -> b') -> p a b -> p a' b'
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(wander)((lambda k: _coconut_base_compose(f, (k, 0, False), (_coconut_partial(fmap, g), 0, False))), p)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimapWandering)  #25 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def lmapWandering(f: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #32 (line in Coconut source)
    """
    lmapWandering :: Traversing p => (a -> b) -> p b c -> p a c
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of(wander)((lambda k: _coconut_base_compose(f, (k, 0, False))), p)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lmapWandering)  #32 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def rmapWandering(g: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #39 (line in Coconut source)
    """
    rmapWandering :: Traversing p => (b -> c) -> p a b -> p a c
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(wander)((lambda k: _coconut_base_compose(k, (_coconut_partial(fmap, g), 0, False))), p)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rmapWandering)  #39 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def firstTraversing(p: T.Any) -> T.Any:  #46 (line in Coconut source)
    """
    firstTraversing :: Traversing p => p a b -> p (a, c) (b, c)
    """  #49 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #50 (line in Coconut source)
        if TYPE_CHECKING:  #50 (line in Coconut source)
            k = _coconut.typing.cast(_coconut.typing.Any, None)  #50 (line in Coconut source)
        else:  #50 (line in Coconut source)
            try: k = _coconut_lambda_locals_0['k'] if 'k' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #50 (line in Coconut source)
            except _coconut.NameError: pass  #50 (line in Coconut source)
        @_coconut_tco  #50 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #50 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #50 (line in Coconut source)
                _coconut_match_set_name_z = _coconut.unmatched  #50 (line in Coconut source)
                x = _coconut.unmatched  #50 (line in Coconut source)
                z = _coconut.unmatched  #50 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #50 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #50 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #50 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #50 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_temp_0[1]  #50 (line in Coconut source)
            if _coconut_match_kwargs:  #50 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)
            x = _coconut_match_set_name_x  #50 (line in Coconut source)
            z = _coconut_match_set_name_z  #50 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #50 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda y: (y, z), k(x))  #50 (line in Coconut source)

        return _coconut_lambda_0  #50 (line in Coconut source)
    return _coconut_tail_call_of(wander)((lambda k: (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: k, ))))), p)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstTraversing)  #46 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def secondTraversing(p: T.Any) -> T.Any:  #53 (line in Coconut source)
    """
    secondTraversing :: Traversing p => p a b -> p (c, a) (c, b)
    """  #56 (line in Coconut source)
    # (not traverseP, since a tuple is a list here, so that would go through both sides)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #58 (line in Coconut source)
        if TYPE_CHECKING:  #58 (line in Coconut source)
            k = _coconut.typing.cast(_coconut.typing.Any, None)  #58 (line in Coconut source)
        else:  #58 (line in Coconut source)
            try: k = _coconut_lambda_locals_1['k'] if 'k' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #58 (line in Coconut source)
            except _coconut.NameError: pass  #58 (line in Coconut source)
        @_coconut_tco  #58 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #58 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_match_set_name_z = _coconut.unmatched  #58 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #58 (line in Coconut source)
                z = _coconut.unmatched  #58 (line in Coconut source)
                x = _coconut.unmatched  #58 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #58 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #58 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #58 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_temp_1[0]  #58 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[1]  #58 (line in Coconut source)
            if _coconut_match_kwargs:  #58 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
            z = _coconut_match_set_name_z  #58 (line in Coconut source)
            x = _coconut_match_set_name_x  #58 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #58 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((z, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda y: (z, y), k(x))  #58 (line in Coconut source)

        return _coconut_lambda_1  #58 (line in Coconut source)
    return _coconut_tail_call_of(wander)((lambda k: (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: k, ))))), p)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondTraversing)  #53 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def leftTraversing(p: T.Any) -> T.Any:  #61 (line in Coconut source)
    """
    leftTraversing :: Traversing p => p a b -> p (Either a c) (Either b c)
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(_swap_either, _swap_either, traverseP(p))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftTraversing)  #61 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def rightTraversing(p: T.Any) -> T.Any:  #68 (line in Coconut source)
    """
    rightTraversing :: Traversing p => p a b -> p (Either c a) (Either c b)
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(traverseP)(p)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightTraversing)  #68 (line in Coconut source)


class _ByTraversing():  #75 (line in Coconut source)
    """What a Traversing is by way of traverse' and wander."""  #76 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)

    @_coconut_tco  #79 (line in Coconut source)
    def __first__(self) -> T.Any:  #79 (line in Coconut source)
        return _coconut_tail_call_of(firstTraversing)(self)  #79 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def __second__(self) -> T.Any:  #81 (line in Coconut source)
        return _coconut_tail_call_of(secondTraversing)(self)  #81 (line in Coconut source)


    @_coconut_tco  #83 (line in Coconut source)
    def __left__(self) -> T.Any:  #83 (line in Coconut source)
        return _coconut_tail_call_of(leftTraversing)(self)  #83 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def __right__(self) -> T.Any:  #85 (line in Coconut source)
        return _coconut_tail_call_of(rightTraversing)(self)  #85 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #85 (line in Coconut source)

class _Bazaar(_coconut.NamedTuple("_Bazaar", [("runBazaar", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]')]), Monadic[T.Any]):  #88 (line in Coconut source)
    """newtype Bazaar a b t = Bazaar {runBazaar :: forall f. Applicative f => (a -> f b) -> f t}"""  #89 (line in Coconut source)

    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('runBazaar',)  #88 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        runBazaar: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runBazaar,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #88 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #88 (line in Coconut source)
        __iter_getitem__ = None  #88 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _Bazaar:  #91 (line in Coconut source)
        return _Bazaar(  #91 (line in Coconut source)
            lambda k: fmap(func, self.runBazaar(k)))  #92 (line in Coconut source)


    @staticmethod  #95 (line in Coconut source)
    def __pure__(x: T.Any) -> _Bazaar:  #96 (line in Coconut source)
        return _Bazaar(const(pure(x)))  #96 (line in Coconut source)


    def __ap__(self, other: _Bazaar) -> _Bazaar:  #98 (line in Coconut source)
        return _Bazaar(lambda k: liftA2((_coconut_back_pipe), self.runBazaar(k), other.runBazaar(k)))  #99 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runBazaar',))  #99 (line in Coconut source)

class _Baz(_coconut.NamedTuple("_Baz", [("runBaz", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]')])):  #102 (line in Coconut source)
    """
    newtype Baz t b a = Baz {runBaz :: forall f. Applicative f => (a -> f b) -> f t}
    -- what a traversal has found, as a Traversable
    """  #106 (line in Coconut source)

    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('runBaz',)  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        runBaz: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runBaz,) = _coconut.data_field_getters(1)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _Baz:  #108 (line in Coconut source)
        return _Baz(lambda k: self.runBaz(_coconut_base_compose(func, (k, 0, False))))  #108 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #110 (line in Coconut source)
        return ((asTypeOf)(self.runBaz(lambda x: Const((x,))), Const(()))  #111 (line in Coconut source)
            ).getConst  #112 (line in Coconut source)


    @_coconut_tco  #114 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #114 (line in Coconut source)
        return _coconut_tail_call_of(_to_baz)(  #115 (line in Coconut source)
            self.runBaz(  #116 (line in Coconut source)
                lambda x: Compose(  #117 (line in Coconut source)
                    fmap((lambda y: _Bazaar(lambda k: k(y))), func(x)))))  #118 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runBaz',))  #115 (line in Coconut source)

if TYPE_CHECKING:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def _to_baz(m: T.Any) -> T.Any:  #124 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #124 (line in Coconut source)
            if _coconut.isinstance(m, _coconut.unhandled_data_type(Pure, 1)[0] or Pure) or _coconut.isinstance(m, _coconut.unhandled_data_type(Compose, 1)[0] or Compose):  #124 (line in Coconut source)
                pass  #124 (line in Coconut source)
            else:  #124 (line in Coconut source)
                _coconut.match_must_be_total(m)  #124 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Compose, 'Compose', 1)  # type: _coconut_matched_fields  # type: ignore  #127 (line in Coconut source)
        if _coconut.isinstance(m, Pure):  #126 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Pure)(m))[0]  #126 (line in Coconut source)
            return pure(_Baz(const(pure(x))))  #126 (line in Coconut source)
        if _coconut.isinstance(m, Compose):  # type: ignore  #127 (line in Coconut source)
            _coconut_case_m_0 = _coconut.data_fields_tuple(_coconut.fields_of(Compose)(m))[0]  # type: ignore  #127 (line in Coconut source)
            return fmap((lambda bazaar: _Baz(lambda k: pure(bazaar.x) if (isinstance)(bazaar, Pure) else bazaar.runBazaar(k))), _coconut_case_m_0)  # type: ignore  #127 (line in Coconut source)


        raise _coconut.NotImplementedError  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    @_coconut_match_params('1 m', {"m": 'T.Any', "return": 'T.Any'})  #124 (line in Coconut source)
    def _to_baz(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        if not _coconut_match_check_0:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #126 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #126 (line in Coconut source)
                        _coconut_match_check_0 = None  #126 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Pure, 'Pure', 1, ())  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)

                return _coconut_tail_call_of(pure)(_Baz(const(pure(x))))  #126 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  # type: ignore  #127 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  # type: ignore  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Compose if TYPE_CHECKING or _coconut_type(Compose) is _coconut_type else _coconut_checkable(Compose)):  # type: ignore  #127 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Compose, 'Compose', 1)  # type: _coconut_matched_fields  # type: ignore  #127 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  # type: ignore  #127 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_5[0]  # type: ignore  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #127 (line in Coconut source)
                            _coconut_match_check_0 = True  # type: ignore  #127 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  # type: ignore  #127 (line in Coconut source)
                        _coconut_match_check_0 = None  # type: ignore  #127 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Compose, 'Compose', 1, ())  # type: ignore  #127 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #127 (line in Coconut source)
                m = _coconut_match_set_name_m  # type: ignore  #127 (line in Coconut source)

                return _coconut_tail_call_of(fmap)((lambda bazaar: _Baz(lambda k: pure(bazaar.x) if (isinstance)(bazaar, Pure) else bazaar.runBazaar(k))), m)  # type: ignore  #127 (line in Coconut source)



        if not _coconut_match_check_0:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_baz', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #124 (line in Coconut source)




def sold(baz: _Baz) -> T.Any:  #132 (line in Coconut source)
    return ((asTypeOf)(baz.runBaz(Identity), Identity(None))  #133 (line in Coconut source)
        ).runIdentity  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sold)  #132 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def wandering(trav: T.Any, within: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #137 (line in Coconut source)
    """wander, for a p with traverse' (given as within) but no __wander__."""  #138 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(lambda s: _Baz(lambda k: trav(k)(s)), sold, within(p))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wandering)  #137 (line in Coconut source)


class CofreeTraversing(_coconut.NamedTuple("CofreeTraversing", [("runCofreeTraversing", 'T.Any')]), _ByTraversing, Rmapped, Wrapper):  #142 (line in Coconut source)
    """
    newtype CofreeTraversing p a b = CofreeTraversing {runCofreeTraversing :: forall f. Traversable f => p (f a) (f b)}
    """  #145 (line in Coconut source)

    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('runCofreeTraversing',)  #142 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #142 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #142 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        runCofreeTraversing: T.Any  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCofreeTraversing,) = _coconut.data_field_getters(1)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #142 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #142 (line in Coconut source)
        __iter_getitem__ = None  #142 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> CofreeTraversing:  #147 (line in Coconut source)
        return CofreeTraversing(dimap(_coconut_partial(fmap, f), _coconut_partial(fmap, g), self.runCofreeTraversing))  #148 (line in Coconut source)


    @_coconut_tco  #150 (line in Coconut source)
    def __wander__(self, trav: T.Any) -> T.Any:  #150 (line in Coconut source)
        return _coconut_tail_call_of(wandering)(trav, (lambda _: self.__biextend__(ident).runCofreeTraversing), self)  #151 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> CofreeTraversing:  #153 (line in Coconut source)
        return CofreeTraversing(  #153 (line in Coconut source)
            nat(self.runCofreeTraversing))  #154 (line in Coconut source)


    @_coconut_tco  #157 (line in Coconut source)
    def __biextract__(self) -> T.Any:  #157 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(  #157 (line in Coconut source)
            Identity, ((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")), self.runCofreeTraversing)  #158 (line in Coconut source)


    def __biextend__(self, func: _coconut.typing.Callable[[CofreeTraversing], T.Any]) -> CofreeTraversing:  #161 (line in Coconut source)
        return CofreeTraversing(  #162 (line in Coconut source)
            func(CofreeTraversing(dimap(Compose, ((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), self.runCofreeTraversing))))  #163 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runCofreeTraversing',))  #162 (line in Coconut source)

runCofreeTraversing = ((lambda _coconut_obj: _coconut_obj.runCofreeTraversing) if TYPE_CHECKING else _coconut.operator.attrgetter("runCofreeTraversing"))  #167 (line in Coconut source)


class FreeTraversing(_coconut.NamedTuple("FreeTraversing", [("after", '_coconut.typing.Callable[[T.Any], T.Any]'), ("inner", 'T.Any'), ("before", '_coconut.typing.Callable[[T.Any], T.Any]')]),  #170 (line in Coconut source)
    _ByTraversing, Rmapped):  #174 (line in Coconut source)
    """
    data FreeTraversing p a b = forall f x y. Traversable f => FreeTraversing (f y -> b) (p x y) (a -> f x)
    """  #177 (line in Coconut source)

    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('after', 'inner', 'before')  #170 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        after: _coconut.typing.Callable[[T.Any], T.Any]  #170 (line in Coconut source)
        inner: T.Any  #170 (line in Coconut source)
        before: _coconut.typing.Callable[[T.Any], T.Any]  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (after, inner, before,) = _coconut.data_field_getters(3)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #170 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #170 (line in Coconut source)
        __iter_getitem__ = None  #170 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> FreeTraversing:  #179 (line in Coconut source)
        return FreeTraversing(_coconut_base_compose(self.after, (g, 0, False)), self.inner, _coconut_base_compose(f, (self.before, 0, False)))  #180 (line in Coconut source)


    @_coconut_tco  #182 (line in Coconut source)
    def __wander__(self, trav: T.Any) -> T.Any:  #182 (line in Coconut source)
        return _coconut_tail_call_of(wandering)(trav, ((lambda _coconut_obj: _coconut_obj.__through__()) if TYPE_CHECKING else _coconut.operator.methodcaller("__through__")), self)  #182 (line in Coconut source)


    def __through__(self) -> FreeTraversing:  #184 (line in Coconut source)
        # traverse'
        return FreeTraversing(  #186 (line in Coconut source)
            _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), (_coconut_partial(fmap, self.after), 0, False)), self.inner, _coconut_base_compose(_coconut_partial(fmap, self.before), (Compose, 0, False)))  #187 (line in Coconut source)


    @_coconut_tco  #190 (line in Coconut source)
    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> FreeTraversing:  #190 (line in Coconut source)
        return _coconut_tail_call_of((self)._replace)(  #190 (line in Coconut source)
            inner=nat(self.inner))  #191 (line in Coconut source)


    @staticmethod  #194 (line in Coconut source)
    def __bireturn__(p: T.Any) -> FreeTraversing:  #195 (line in Coconut source)
        return FreeTraversing(  #195 (line in Coconut source)
            ((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")), p, Identity)  #196 (line in Coconut source)


    def __bibind__(self, func: _coconut.typing.Callable[[T.Any], FreeTraversing]) -> FreeTraversing:  #199 (line in Coconut source)
        _coconut_where_inside_0 = func(self.inner)  #205 (line in Coconut source)

        return FreeTraversing(  #200 (line in Coconut source)
            _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), (_coconut_partial(fmap, _coconut_where_inside_0.after), 0, False), (self.after, 0, False)),  #201 (line in Coconut source)
            _coconut_where_inside_0.inner,  #202 (line in Coconut source)
            _coconut_base_compose(self.before, (_coconut_partial(fmap, _coconut_where_inside_0.before), 0, False), (Compose, 0, False)))  #203 (line in Coconut source)


    @staticmethod  #207 (line in Coconut source)
    def __unit__(p: T.Any) -> CofreeTraversing:  #208 (line in Coconut source)
        return CofreeTraversing(  #208 (line in Coconut source)
            FreeTraversing(ident, p, ident))  #209 (line in Coconut source)


    @_coconut_tco  #212 (line in Coconut source)
    def __counit__(self) -> T.Any:  #212 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(  #212 (line in Coconut source)
            self.before, self.after, self.inner.runCofreeTraversing)  #213 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('after', 'inner', 'before'))  #212 (line in Coconut source)

__all__ = [  #217 (line in Coconut source)
    "traverseP",  #218 (line in Coconut source)
    "wander",  #219 (line in Coconut source)
    "CofreeTraversing",  #220 (line in Coconut source)
    "runCofreeTraversing",  #221 (line in Coconut source)
    "FreeTraversing",  #222 (line in Coconut source)
    "dimapWandering",  #223 (line in Coconut source)
    "lmapWandering",  #224 (line in Coconut source)
    "rmapWandering",  #225 (line in Coconut source)
    "firstTraversing",  #226 (line in Coconut source)
    "secondTraversing",  #227 (line in Coconut source)
    "leftTraversing",  #228 (line in Coconut source)
    "rightTraversing"]  #229 (line in Coconut source)
