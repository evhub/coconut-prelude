#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x20e71633

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Profunctor/Mapping.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Profunctor.Mapping (the profunctors package): profunctors that go
through any Functor, and the cofree and free ones.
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

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.newtype import Wrapper  #9 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #10 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #11 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #12 (line in Coconut source)
from prelude.Data.Profunctor import map_  #12 (line in Coconut source)
from prelude.Data.Profunctor import roam  #12 (line in Coconut source)
from prelude.Data.Profunctor.Internal import Rmapped  #13 (line in Coconut source)


@_coconut_tco  #16 (line in Coconut source)
def wanderMapping(trav: T.Any, p: T.Any) -> T.Any:  #16 (line in Coconut source)
    """
    wanderMapping :: Mapping p => (forall f. Applicative f => (a -> f b) -> s -> f t) -> p a b -> p s t
    """  #19 (line in Coconut source)
    return _coconut_tail_call_of(roam)((lambda func: _coconut_base_compose(trav(_coconut_base_compose(func, (Identity, 0, False))), (_run_identity, 0, False))), p)  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wanderMapping)  #16 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    def _run_identity(m: T.Any) -> T.Any:  #23 (line in Coconut source)
        """runIdentity, of a pure too."""  #23 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #26 (line in Coconut source)
        if _coconut.isinstance(m, Identity):  #26 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Identity)(m))[0]  #26 (line in Coconut source)
            return x  #26 (line in Coconut source)
        return m.x  #27 (line in Coconut source)


#: traverseMapping :: (Mapping p, Functor f) => p a b -> p (f a) (f b)
else:  #23 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'T.Any'})  #23 (line in Coconut source)
    def _run_identity(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #23 (line in Coconut source)
        """runIdentity, of a pure too."""  #23 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #23 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #23 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #23 (line in Coconut source)
        if not _coconut_match_check_0:  #26 (line in Coconut source)
            if _coconut_match_args_len == 1:  #26 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Identity if TYPE_CHECKING or _coconut_type(Identity) is _coconut_type else _coconut_checkable(Identity)):  #26 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #26 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #26 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #26 (line in Coconut source)
                        if not _coconut_match_kwargs:  #26 (line in Coconut source)
                            _coconut_match_check_0 = True  #26 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #26 (line in Coconut source)
                        _coconut_match_check_0 = None  #26 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Identity, 'Identity', 1, ())  #26 (line in Coconut source)
            if _coconut_match_check_0:  #26 (line in Coconut source)
                x = _coconut_match_set_name_x  #26 (line in Coconut source)

                return x  #26 (line in Coconut source)

        if not _coconut_match_check_0:  #27 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #27 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_2  #27 (line in Coconut source)
                if not _coconut_match_kwargs:  #27 (line in Coconut source)
                    _coconut_match_check_0 = True  #27 (line in Coconut source)
            if _coconut_match_check_0:  #27 (line in Coconut source)
                m = _coconut_match_set_name_m  #27 (line in Coconut source)

                return m.x  #27 (line in Coconut source)




        if not _coconut_match_check_0:  #23 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_identity', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #23 (line in Coconut source)




traverseMapping = map_  #31 (line in Coconut source)

#: closedMapping :: Mapping p => p a b -> p (x -> a) (x -> b)
closedMapping = map_  #34 (line in Coconut source)


class _ByMapping():  #37 (line in Coconut source)
    """What a Mapping is by way of map'."""  #38 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)

    # (not map', since a tuple is a list here, so that would map both sides)
    @_coconut_tco  #42 (line in Coconut source)
    def __second__(self) -> T.Any:  #42 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #42 (line in Coconut source)
            if TYPE_CHECKING:  #42 (line in Coconut source)
                func = _coconut.typing.cast(_coconut.typing.Any, None)  #42 (line in Coconut source)
            else:  #42 (line in Coconut source)
                try: func = _coconut_lambda_locals_0['func'] if 'func' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #42 (line in Coconut source)
                except _coconut.NameError: pass  #42 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #42 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)
                if TYPE_CHECKING:  #42 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut.unmatched  #42 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #42 (line in Coconut source)
                    z = _coconut.unmatched  #42 (line in Coconut source)
                    x = _coconut.unmatched  #42 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #42 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #42 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #42 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #42 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #42 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_3[0]  #42 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[1]  #42 (line in Coconut source)
                if _coconut_match_kwargs:  #42 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)
                z = _coconut_match_set_name_z  #42 (line in Coconut source)
                x = _coconut_match_set_name_x  #42 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #42 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((z, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #42 (line in Coconut source)
                return (z, func(x))  #42 (line in Coconut source)

            return _coconut_lambda_0  #42 (line in Coconut source)
        return _coconut_tail_call_of(roam)((lambda func: (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: func, ))))), self)  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __right__(self) -> T.Any:  #44 (line in Coconut source)
        return _coconut_tail_call_of(map_)(self)  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __closed__(self) -> T.Any:  #46 (line in Coconut source)
        return _coconut_tail_call_of(map_)(self)  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __wander__(self, trav: T.Any) -> T.Any:  #48 (line in Coconut source)
        return _coconut_tail_call_of(wanderMapping)(trav, self)  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #48 (line in Coconut source)

class CofreeMapping(_coconut.NamedTuple("CofreeMapping", [("runCofreeMapping", 'T.Any')]), _ByMapping, Rmapped, Wrapper):  #51 (line in Coconut source)
    """
    newtype CofreeMapping p a b = CofreeMapping {runCofreeMapping :: forall f. Functor f => p (f a) (f b)}
    """  #54 (line in Coconut source)

    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('runCofreeMapping',)  #51 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        runCofreeMapping: T.Any  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCofreeMapping,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #51 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #51 (line in Coconut source)
        __iter_getitem__ = None  #51 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> CofreeMapping:  #56 (line in Coconut source)
        return CofreeMapping(dimap(_coconut_partial(fmap, f), _coconut_partial(fmap, g), self.runCofreeMapping))  #57 (line in Coconut source)


    def __map__(self) -> T.Any:  #59 (line in Coconut source)
        return self.__biextend__(ident).runCofreeMapping  #59 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> CofreeMapping:  #61 (line in Coconut source)
        return CofreeMapping(  #61 (line in Coconut source)
            nat(self.runCofreeMapping))  #62 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def __biextract__(self) -> T.Any:  #65 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(  #65 (line in Coconut source)
            Identity, ((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")), self.runCofreeMapping)  #66 (line in Coconut source)


    def __biextend__(self, func: _coconut.typing.Callable[[CofreeMapping], T.Any]) -> CofreeMapping:  #69 (line in Coconut source)
        return CofreeMapping(  #70 (line in Coconut source)
            func(CofreeMapping(dimap(Compose, ((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), self.runCofreeMapping))))  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runCofreeMapping',))  #70 (line in Coconut source)

runCofreeMapping = ((lambda _coconut_obj: _coconut_obj.runCofreeMapping) if TYPE_CHECKING else _coconut.operator.attrgetter("runCofreeMapping"))  #75 (line in Coconut source)


class FreeMapping(_coconut.NamedTuple("FreeMapping", [("after", '_coconut.typing.Callable[[T.Any], T.Any]'), ("inner", 'T.Any'), ("before", '_coconut.typing.Callable[[T.Any], T.Any]')]),  #78 (line in Coconut source)
    _ByMapping, Rmapped):  #82 (line in Coconut source)
    """
    data FreeMapping p a b = forall f x y. Functor f => FreeMapping (f y -> b) (p x y) (a -> f x)
    """  #85 (line in Coconut source)

    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('after', 'inner', 'before')  #78 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #78 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #78 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        after: _coconut.typing.Callable[[T.Any], T.Any]  #78 (line in Coconut source)
        inner: T.Any  #78 (line in Coconut source)
        before: _coconut.typing.Callable[[T.Any], T.Any]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (after, inner, before,) = _coconut.data_field_getters(3)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #78 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #78 (line in Coconut source)
        __iter_getitem__ = None  #78 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> FreeMapping:  #87 (line in Coconut source)
        return FreeMapping(_coconut_base_compose(self.after, (g, 0, False)), self.inner, _coconut_base_compose(f, (self.before, 0, False)))  #88 (line in Coconut source)


    def __map__(self) -> FreeMapping:  #90 (line in Coconut source)
        return FreeMapping(  #91 (line in Coconut source)
            _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), (_coconut_partial(fmap, self.after), 0, False)), self.inner, _coconut_base_compose(_coconut_partial(fmap, self.before), (Compose, 0, False)))  #92 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> FreeMapping:  #95 (line in Coconut source)
        return _coconut_tail_call_of((self)._replace)(  #95 (line in Coconut source)
            inner=nat(self.inner))  #96 (line in Coconut source)


    @staticmethod  #99 (line in Coconut source)
    def __bireturn__(p: T.Any) -> FreeMapping:  #100 (line in Coconut source)
        return FreeMapping(((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity")), p, Identity)  #100 (line in Coconut source)


    def __bibind__(self, func: _coconut.typing.Callable[[T.Any], FreeMapping]) -> FreeMapping:  #102 (line in Coconut source)
        _coconut_where_inside_0 = func(self.inner)  #108 (line in Coconut source)

        return FreeMapping(  #103 (line in Coconut source)
            _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), (_coconut_partial(fmap, _coconut_where_inside_0.after), 0, False), (self.after, 0, False)),  #104 (line in Coconut source)
            _coconut_where_inside_0.inner,  #105 (line in Coconut source)
            _coconut_base_compose(self.before, (_coconut_partial(fmap, _coconut_where_inside_0.before), 0, False), (Compose, 0, False)))  #106 (line in Coconut source)


    @staticmethod  #110 (line in Coconut source)
    def __unit__(p: T.Any) -> CofreeMapping:  #111 (line in Coconut source)
        return CofreeMapping(FreeMapping(ident, p, ident))  #111 (line in Coconut source)


    @_coconut_tco  #113 (line in Coconut source)
    def __counit__(self) -> T.Any:  #113 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(  #113 (line in Coconut source)
            self.before, self.after, self.inner.runCofreeMapping)  #114 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('after', 'inner', 'before'))  #113 (line in Coconut source)

__all__ = [  #118 (line in Coconut source)
    "map_",  #119 (line in Coconut source)
    "roam",  #120 (line in Coconut source)
    "wanderMapping",  #121 (line in Coconut source)
    "traverseMapping",  #122 (line in Coconut source)
    "closedMapping",  #123 (line in Coconut source)
    "CofreeMapping",  #124 (line in Coconut source)
    "runCofreeMapping",  #125 (line in Coconut source)
    "FreeMapping"]  #126 (line in Coconut source)
