#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbe15887d

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Profunctor/Closed.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Profunctor.Closed (the profunctors package): profunctors that go
through functions, and the cofree and free ones.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.newtype import Wrapper  #8 (line in Coconut source)
from prelude.Control.Category import andThen  #9 (line in Coconut source)
from prelude.Data.Profunctor import closed  #10 (line in Coconut source)
from prelude.Data.Profunctor import curry_  #10 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #10 (line in Coconut source)
from prelude.Data.Profunctor import first_  #10 (line in Coconut source)
from prelude.Data.Profunctor.Internal import Rmapped  #11 (line in Coconut source)


@_coconut_tco  #14 (line in Coconut source)
def _at_unit(func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #14 (line in Coconut source)
    return _coconut_tail_call_of(func)(())  #14 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_unit)  #14 (line in Coconut source)


class Closure(_coconut.NamedTuple("Closure", [("runClosure", 'T.Any')]), Rmapped, Wrapper):  #17 (line in Coconut source)
    """
    newtype Closure p a b = Closure {runClosure :: forall x. p (x -> a) (x -> b)}
    -- the cofree Closed profunctor
    """  #21 (line in Coconut source)

    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('runClosure',)  #17 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #17 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #17 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        runClosure: T.Any  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runClosure,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #17 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #17 (line in Coconut source)
        __iter_getitem__ = None  #17 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Closure:  #23 (line in Coconut source)
        return Closure(dimap((lambda k: _coconut_base_compose(k, (f, 0, False))), (lambda k: _coconut_base_compose(k, (g, 0, False))), self.runClosure))  #24 (line in Coconut source)


    def __closed__(self) -> T.Any:  #26 (line in Coconut source)
        return self.__biextend__(ident).runClosure  #26 (line in Coconut source)


    def __first__(self) -> Closure:  #28 (line in Coconut source)
        if TYPE_CHECKING:  #29 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(lambda x: (k1(x), k2(x))) for [k1, k2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #32 (line in Coconut source)
        else:  #29 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #29 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)
                if TYPE_CHECKING:  #29 (line in Coconut source)
                    _coconut_match_set_name_k1 = _coconut.unmatched  #29 (line in Coconut source)
                    _coconut_match_set_name_k2 = _coconut.unmatched  #29 (line in Coconut source)
                    k1 = _coconut.unmatched  #32 (line in Coconut source)
                    k2 = _coconut.unmatched  #32 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #29 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #29 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #29 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((k1, k2))', _coconut_match_args, _coconut_match_kwargs)  #29 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #29 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #29 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((k1, k2))', _coconut_match_args, _coconut_match_kwargs)  #29 (line in Coconut source)
                _coconut_match_set_name_k1 = _coconut_match_temp_0[0]  #29 (line in Coconut source)
                _coconut_match_set_name_k2 = _coconut_match_temp_0[1]  #29 (line in Coconut source)
                if _coconut_match_kwargs:  #29 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((k1, k2))', _coconut_match_args, _coconut_match_kwargs)  #29 (line in Coconut source)
                k1 = _coconut_match_set_name_k1  #29 (line in Coconut source)
                k2 = _coconut_match_set_name_k2  #29 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #29 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((k1, k2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #29 (line in Coconut source)
                return lambda x: (k1(x), k2(x))  #32 (line in Coconut source)

        return Closure(  #29 (line in Coconut source)
            dimap(  #30 (line in Coconut source)
                lambda k: (_coconut_base_compose(k, (_coconut.operator.itemgetter((0)), 0, False)), _coconut_base_compose(k, (_coconut.operator.itemgetter((1)), 0, False))),  #31 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(lambda x: (k1(x), k2(x))) for [k1, k2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #32 (line in Coconut source)
                first_(self.runClosure)))  #33 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Closure:  #38 (line in Coconut source)
        return Closure(lambda k: _coconut_base_compose(k, (func, 0, False)))  #38 (line in Coconut source)


    def __andThen__(self, other: Closure) -> Closure:  #40 (line in Coconut source)
        return Closure(  #40 (line in Coconut source)
            (andThen)(self.runClosure, other.runClosure))  #41 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Closure:  #44 (line in Coconut source)
        return Closure(nat(self.runClosure))  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __biextract__(self) -> T.Any:  #46 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(const, _at_unit, self.runClosure)  #46 (line in Coconut source)


    def __biextend__(self, func: _coconut.typing.Callable[[Closure], T.Any]) -> Closure:  #48 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                k = _coconut.typing.cast(_coconut.typing.Any, None)  #49 (line in Coconut source)
            else:  #49 (line in Coconut source)
                try: k = _coconut_lambda_locals_0['k'] if 'k' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #49 (line in Coconut source)
                except _coconut.NameError: pass  #49 (line in Coconut source)
            @_coconut_tco  #49 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #49 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
                if TYPE_CHECKING:  #49 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #49 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #49 (line in Coconut source)
                    x = _coconut.unmatched  #49 (line in Coconut source)
                    y = _coconut.unmatched  #49 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #49 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #49 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #49 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #49 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #49 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #49 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1[1]  #49 (line in Coconut source)
                if _coconut_match_kwargs:  #49 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)
                x = _coconut_match_set_name_x  #49 (line in Coconut source)
                y = _coconut_match_set_name_y  #49 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #49 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #49 (line in Coconut source)
                return _coconut_tail_call_of(k(x))(y)  #53 (line in Coconut source)

            return _coconut_lambda_1  #49 (line in Coconut source)
        return Closure(  #49 (line in Coconut source)
            func(  #50 (line in Coconut source)
                Closure(  #51 (line in Coconut source)
                    dimap(  #52 (line in Coconut source)
                        lambda k: (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: k, )))),  #53 (line in Coconut source)
                        lambda k: lambda x: lambda y: k((x, y)),  #54 (line in Coconut source)
                        self.runClosure))))  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runClosure',))  #49 (line in Coconut source)

runClosure = ((lambda _coconut_obj: _coconut_obj.runClosure) if TYPE_CHECKING else _coconut.operator.attrgetter("runClosure"))  #62 (line in Coconut source)


def close(nat: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> Closure:  #65 (line in Coconut source)
    """
    close :: Closed p => (p :-> q) -> p :-> Closure q
    """  #68 (line in Coconut source)
    return Closure(nat(closed(p)))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(close)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def unclose(nat: _coconut.typing.Callable[[T.Any], Closure], p: T.Any) -> T.Any:  #72 (line in Coconut source)
    """
    unclose :: Profunctor q => (p :-> Closure q) -> p :-> q
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(nat(p).__biextract__)()  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unclose)  #72 (line in Coconut source)


class Environment(_coconut.NamedTuple("Environment", [("after", '_coconut.typing.Callable[[T.Any], T.Any]'), ("inner", 'T.Any'), ("before", '_coconut.typing.Callable[[T.Any], _coconut.typing.Callable[[T.Any], T.Any]]')]),  #79 (line in Coconut source)
    Rmapped):  #83 (line in Coconut source)
    """
    data Environment p a b = forall x y z. Environment ((z -> y) -> b) (p x y) (a -> z -> x)
    -- the free Closed profunctor
    """  #87 (line in Coconut source)

    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('after', 'inner', 'before')  #79 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #79 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #79 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        after: _coconut.typing.Callable[[T.Any], T.Any]  #79 (line in Coconut source)
        inner: T.Any  #79 (line in Coconut source)
        before: _coconut.typing.Callable[[T.Any], _coconut.typing.Callable[[T.Any], T.Any]]  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (after, inner, before,) = _coconut.data_field_getters(3)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #79 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #79 (line in Coconut source)
        __iter_getitem__ = None  #79 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Environment:  #89 (line in Coconut source)
        return Environment(_coconut_base_compose(self.after, (g, 0, False)), self.inner, _coconut_base_compose(f, (self.before, 0, False)))  #90 (line in Coconut source)


    def __closed__(self) -> Environment:  #92 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                k = _coconut.typing.cast(_coconut.typing.Any, None)  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                try: k = _coconut_lambda_locals_1['k'] if 'k' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #93 (line in Coconut source)
                except _coconut.NameError: pass  #93 (line in Coconut source)
            @_coconut_tco  #93 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #93 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
                if TYPE_CHECKING:  #93 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut.unmatched  #93 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #93 (line in Coconut source)
                    z = _coconut.unmatched  #93 (line in Coconut source)
                    x = _coconut.unmatched  #93 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #93 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #93 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #93 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #93 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #93 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_2[0]  #93 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[1]  #93 (line in Coconut source)
                if _coconut_match_kwargs:  #93 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((z, x))', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)
                z = _coconut_match_set_name_z  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #93 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((z, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #93 (line in Coconut source)
                return _coconut_tail_call_of(self.before(k(x)))(z)  #96 (line in Coconut source)

            return _coconut_lambda_2  #93 (line in Coconut source)
        return Environment(  #93 (line in Coconut source)
            lambda k: lambda x: self.after(lambda z: k((z, x))),  #94 (line in Coconut source)
            self.inner,  #95 (line in Coconut source)
            lambda k: (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: k, )))))  #96 (line in Coconut source)


    @_coconut_tco  #99 (line in Coconut source)
    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Environment:  #99 (line in Coconut source)
        return _coconut_tail_call_of((self)._replace)(  #99 (line in Coconut source)
            inner=nat(self.inner))  #100 (line in Coconut source)


    @staticmethod  #103 (line in Coconut source)
    def __bireturn__(p: T.Any) -> Environment:  #104 (line in Coconut source)
        return Environment(_at_unit, p, const)  #104 (line in Coconut source)


    def __bibind__(self, func: _coconut.typing.Callable[[T.Any], Environment]) -> Environment:  #106 (line in Coconut source)
        _coconut_where_inside_0 = func(self.inner)  #114 (line in Coconut source)

        def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                a = _coconut.typing.cast(_coconut.typing.Any, None)  #112 (line in Coconut source)
            else:  #107 (line in Coconut source)
                try: a = _coconut_lambda_locals_2['a'] if 'a' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #107 (line in Coconut source)
                except _coconut.NameError: pass  #107 (line in Coconut source)
            @_coconut_tco  #107 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #107 (line in Coconut source)
            def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
                if TYPE_CHECKING:  #107 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #107 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #107 (line in Coconut source)
                    x = _coconut.unmatched  #107 (line in Coconut source)
                    y = _coconut.unmatched  #107 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #107 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #107 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #107 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #107 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #107 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #107 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3[1]  #107 (line in Coconut source)
                if _coconut_match_kwargs:  #107 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)
                x = _coconut_match_set_name_x  #107 (line in Coconut source)
                y = _coconut_match_set_name_y  #107 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #107 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_where_inside_0.before(self.before(a)(x)))(y)  #112 (line in Coconut source)

            return _coconut_lambda_3  #107 (line in Coconut source)
        return Environment(  #107 (line in Coconut source)
            lambda k: self.after(  #108 (line in Coconut source)
                lambda x: _coconut_where_inside_0.after(lambda y: k((x, y)))),  #109 (line in Coconut source)
            _coconut_where_inside_0.inner,  #111 (line in Coconut source)
            lambda a: (_coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: a, )))))  #112 (line in Coconut source)


    @staticmethod  #116 (line in Coconut source)
    def __unit__(p: T.Any) -> Closure:  #117 (line in Coconut source)
        return Closure(Environment(ident, p, ident))  #117 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def __counit__(self) -> T.Any:  #119 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(self.before, self.after, self.inner.runClosure)  #119 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('after', 'inner', 'before'))  #119 (line in Coconut source)

__all__ = [  #122 (line in Coconut source)
    "closed",  #123 (line in Coconut source)
    "curry_",  #124 (line in Coconut source)
    "Closure",  #125 (line in Coconut source)
    "runClosure",  #126 (line in Coconut source)
    "close",  #127 (line in Coconut source)
    "unclose",  #128 (line in Coconut source)
    "Environment"]  #129 (line in Coconut source)
