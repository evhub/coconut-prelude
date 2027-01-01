#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf6d58428

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Functor/Kan/Ran.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Kan.Ran (the kan-extensions package): right Kan extensions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from prelude.base.newtype import Wrapper  #8 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #9 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #10 (line in Coconut source)
from prelude.Data.Functor.Rep import askRep  #11 (line in Coconut source)
from prelude.Data.Functor.Rep import index  #11 (line in Coconut source)


class Ran(_coconut.NamedTuple("Ran", [("runRan", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]')]), Wrapper):  #14 (line in Coconut source)
    """
    newtype Ran g h a = Ran {runRan :: forall b. (a -> g b) -> h b}
    -- a Functor, whatever g and h are
    """  #18 (line in Coconut source)

    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('runRan',)  #14 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #14 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #14 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        runRan: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runRan,) = _coconut.data_field_getters(1)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #14 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #14 (line in Coconut source)
        __iter_getitem__ = None  #14 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Ran:  #20 (line in Coconut source)
        return Ran(lambda k: self.runRan(_coconut_base_compose(func, (k, 0, False))))  #20 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runRan',))  #20 (line in Coconut source)

@_coconut_tco  #23 (line in Coconut source)
def runRan(m: Ran, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #23 (line in Coconut source)
    """
    runRan :: Ran g h a -> (a -> g b) -> h b
    """  #26 (line in Coconut source)
    return _coconut_tail_call_of(m.runRan)(k)  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRan)  #23 (line in Coconut source)


def toRan(nat: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> Ran:  #30 (line in Coconut source)
    """
    toRan :: Functor k => (forall a. k (g a) -> h a) -> k b -> Ran g h b
    """  #33 (line in Coconut source)
    return Ran(lambda k: nat(fmap(k, xs)))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRan)  #30 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def fromRan(nat: _coconut.typing.Callable[[T.Any], Ran], xs: T.Any) -> T.Any:  #37 (line in Coconut source)
    """
    fromRan :: (forall a. k a -> Ran g h a) -> k (g b) -> h b
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(nat(xs).runRan)(ident)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRan)  #37 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def gran(m: Ran) -> T.Any:  #44 (line in Coconut source)
    """
    gran :: Ran g h (g a) -> h a
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(m.runRan)(ident)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gran)  #44 (line in Coconut source)


def composeRan(m: Ran) -> Ran:  #51 (line in Coconut source)
    """
    composeRan :: Ran f (Ran g h) a -> Ran (Compose f g) h a
    """  #54 (line in Coconut source)
    return Ran(lambda k: gran(m.runRan(_coconut_base_compose(k, (((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), 0, False)))))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composeRan)  #51 (line in Coconut source)


def decomposeRan(m: Ran) -> Ran:  #58 (line in Coconut source)
    """
    decomposeRan :: Functor f => Ran (Compose f g) h a -> Ran f (Ran g h) a
    """  #61 (line in Coconut source)
    return Ran(lambda f: Ran(lambda g: m.runRan(_coconut_base_compose(f, (_coconut_partial(fmap, g), 0, False), (Compose, 0, False)))))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decomposeRan)  #58 (line in Coconut source)


def repToRan(position: T.Any, x: T.Any) -> Ran:  #65 (line in Coconut source)
    """
    repToRan :: Representable u => Rep u -> a -> Ran u Identity a
    """  #68 (line in Coconut source)
    return Ran(lambda k: Identity(index(k(x), position)))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repToRan)  #65 (line in Coconut source)


def ranToRep(like: T.Any, m: Ran) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #72 (line in Coconut source)
    """
    ranToRep :: Representable u => Ran u Identity a -> (Rep u, a)
    -- like is any value of u (see Data.Functor.Rep)
    """  #76 (line in Coconut source)
    return ranToComposedRep(like, m).runIdentity  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ranToRep)  #72 (line in Coconut source)


def composedRepToRan(xs: T.Any) -> Ran:  #80 (line in Coconut source)
    """
    composedRepToRan :: (Representable u, Functor h) => h (Rep u, a) -> Ran u h a
    """  #83 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            k = _coconut.typing.cast(_coconut.typing.Any, None)  #84 (line in Coconut source)
        else:  #84 (line in Coconut source)
            try: k = _coconut_lambda_locals_0['k'] if 'k' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #84 (line in Coconut source)
            except _coconut.NameError: pass  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(index(k(x), position)) for [position, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #84 (line in Coconut source)
        else:  #84 (line in Coconut source)
            @_coconut_tco  #84 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #84 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
                if TYPE_CHECKING:  #84 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut.unmatched  #84 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #84 (line in Coconut source)
                    position = _coconut.unmatched  #84 (line in Coconut source)
                    x = _coconut.unmatched  #84 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #84 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((position, x))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #84 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #84 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((position, x))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
                _coconut_match_set_name_position = _coconut_match_temp_0[0]  #84 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[1]  #84 (line in Coconut source)
                if _coconut_match_kwargs:  #84 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((position, x))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
                position = _coconut_match_set_name_position  #84 (line in Coconut source)
                x = _coconut_match_set_name_x  #84 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #84 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((position, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)
                return _coconut_tail_call_of(index)(k(x), position)  #84 (line in Coconut source)

        return _coconut_lambda_0  #84 (line in Coconut source)
    return Ran(lambda k: fmap((((lambda _coconut_lambda_arg_0: ([(index(k(x), position)) for [position, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: k, ))))), xs))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composedRepToRan)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def ranToComposedRep(like: T.Any, m: Ran) -> T.Any:  #87 (line in Coconut source)
    """
    ranToComposedRep :: Representable u => Ran u h a -> h (Rep u, a)
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(m.runRan)(lambda x: fmap((lambda position: (position, x)), askRep(like)))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ranToComposedRep)  #87 (line in Coconut source)


__all__ = [  #94 (line in Coconut source)
    "Ran",  #95 (line in Coconut source)
    "runRan",  #96 (line in Coconut source)
    "toRan",  #97 (line in Coconut source)
    "fromRan",  #98 (line in Coconut source)
    "gran",  #99 (line in Coconut source)
    "composeRan",  #100 (line in Coconut source)
    "decomposeRan",  #101 (line in Coconut source)
    "repToRan",  #102 (line in Coconut source)
    "ranToRep",  #103 (line in Coconut source)
    "composedRepToRan",  #104 (line in Coconut source)
    "ranToComposedRep"]  #105 (line in Coconut source)
