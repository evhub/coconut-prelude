#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x328a067

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Profunctor/Strong.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Profunctor.Strong (the profunctors package): profunctors that let
something pass by beside them, and the cofree and free ones.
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
from prelude.Data.Profunctor import dimap  #10 (line in Coconut source)
from prelude.Data.Profunctor import first_  #10 (line in Coconut source)
from prelude.Data.Profunctor import left_  #10 (line in Coconut source)
from prelude.Data.Profunctor import second_  #10 (line in Coconut source)
from prelude.Data.Profunctor import strong  #10 (line in Coconut source)
from prelude.Data.Profunctor import uncurry_  #10 (line in Coconut source)
from prelude.Data.Profunctor import unfirst  #10 (line in Coconut source)
from prelude.Data.Profunctor import unsecond  #10 (line in Coconut source)
from prelude.Data.Profunctor.Internal import Rmapped  #20 (line in Coconut source)
from prelude.Data.Profunctor.Internal import Within  #20 (line in Coconut source)
from prelude.base.types import Either  #21 (line in Coconut source)
from prelude.base.types import Left  #21 (line in Coconut source)
from prelude.base.types import Right  #21 (line in Coconut source)


def _with_unit(x: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #24 (line in Coconut source)
    return (x, ())  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_unit)  #24 (line in Coconut source)


def _on_first(f: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #27 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #27 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)
        if TYPE_CHECKING:  #27 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #27 (line in Coconut source)
            _coconut_match_set_name_z = _coconut.unmatched  #27 (line in Coconut source)
            x = _coconut.unmatched  #27 (line in Coconut source)
            z = _coconut.unmatched  #27 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #27 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #27 (line in Coconut source)
        _coconut_match_set_name_z = _coconut_match_temp_0[1]  #27 (line in Coconut source)
        if _coconut_match_kwargs:  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, z))', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)
        x = _coconut_match_set_name_x  #27 (line in Coconut source)
        z = _coconut_match_set_name_z  #27 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #27 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #27 (line in Coconut source)
        return (f(x), z)  #27 (line in Coconut source)

    return _coconut_lambda_0  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_first)  #27 (line in Coconut source)


class Tambara(_coconut.NamedTuple("Tambara", [("runTambara", 'T.Any')]), Rmapped, Wrapper):  #30 (line in Coconut source)
    """
    newtype Tambara p a b = Tambara {runTambara :: forall c. p (a, c) (b, c)}
    -- the cofree Strong profunctor
    """  #34 (line in Coconut source)

    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('runTambara',)  #30 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        runTambara: T.Any  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runTambara,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #30 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #30 (line in Coconut source)
        __iter_getitem__ = None  #30 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Tambara:  #36 (line in Coconut source)
        return Tambara(dimap(_on_first(f), _on_first(g), self.runTambara))  #37 (line in Coconut source)


    def __first__(self) -> T.Any:  #39 (line in Coconut source)
        return self.__biextend__(ident).runTambara  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Tambara:  #42 (line in Coconut source)
        return Tambara(_on_first(func))  #42 (line in Coconut source)


    def __andThen__(self, other: Tambara) -> Tambara:  #44 (line in Coconut source)
        return Tambara(  #44 (line in Coconut source)
            (andThen)(self.runTambara, other.runTambara))  #45 (line in Coconut source)


    def __left__(self) -> Tambara:  #48 (line in Coconut source)
        return Tambara(  #48 (line in Coconut source)
            dimap(_distributed, _factored, left_(self.runTambara)))  #49 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Tambara:  #52 (line in Coconut source)
        return Tambara(nat(self.runTambara))  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __biextract__(self) -> T.Any:  #54 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(_with_unit, _coconut.operator.itemgetter((0)), self.runTambara)  #54 (line in Coconut source)


    def __biextend__(self, func: _coconut.typing.Callable[[Tambara], T.Any]) -> Tambara:  #56 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((x, (y, z))) for [_coconut_lambda_arg_0_0, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, y] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #57 (line in Coconut source)
        else:  #57 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #57 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #57 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut.unmatched  #57 (line in Coconut source)
                    x = _coconut.unmatched  #57 (line in Coconut source)
                    y = _coconut.unmatched  #57 (line in Coconut source)
                    z = _coconut.unmatched  #57 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #57 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #57 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((x, y), z))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #57 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((x, y), z))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #57 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_1[1]  #57 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((x, y), z))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #57 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_2[1]  #57 (line in Coconut source)
                if _coconut_match_kwargs:  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((x, y), z))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)
                y = _coconut_match_set_name_y  #57 (line in Coconut source)
                z = _coconut_match_set_name_z  #57 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #57 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((x, y), z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                return (x, (y, z))  #57 (line in Coconut source)

        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(((x, y), z)) for [x, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [y, z] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #57 (line in Coconut source)
        else:  #57 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #57 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #57 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut.unmatched  #57 (line in Coconut source)
                    x = _coconut.unmatched  #57 (line in Coconut source)
                    y = _coconut.unmatched  #57 (line in Coconut source)
                    z = _coconut.unmatched  #57 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #57 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #57 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, (y, z)))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #57 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, (y, z)))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #57 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_temp_3[1]  #57 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, (y, z)))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_4[0]  #57 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_4[1]  #57 (line in Coconut source)
                if _coconut_match_kwargs:  #57 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, (y, z)))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)
                y = _coconut_match_set_name_y  #57 (line in Coconut source)
                z = _coconut_match_set_name_z  #57 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #57 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, (y, z)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                return ((x, y), z)  #57 (line in Coconut source)

        return Tambara(  #57 (line in Coconut source)
            func(  #58 (line in Coconut source)
                Tambara(  #59 (line in Coconut source)
                    dimap(  #60 (line in Coconut source)
                        (((lambda _coconut_lambda_arg_0: ([((x, (y, z))) for [_coconut_lambda_arg_0_0, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, y] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #61 (line in Coconut source)
                        (((lambda _coconut_lambda_arg_0: ([(((x, y), z)) for [x, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [y, z] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #62 (line in Coconut source)
                        self.runTambara))))  #63 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runTambara',))  #57 (line in Coconut source)

if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def _distributed(pair: (_coconut.typing.Tuple[Either, T.Any])) -> Either:  #70 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #70 (line in Coconut source)
            if _coconut.isinstance(pair, _coconut.tuple) and _coconut.len(pair) == 2:  #70 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = pair[0]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #70 (line in Coconut source)
                    pass  #70 (line in Coconut source)
                else:  #70 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #70 (line in Coconut source)
            else:  #70 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(pair, pair if not _coconut.isinstance(pair, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #70 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pair,)))  #72 (line in Coconut source)
        if _coconut.isinstance(pair, _coconut.abc.Sequence) and _coconut.len(pair) == 2 and _coconut.bool():  #72 (line in Coconut source)
            _coconut_case_item_0 = pair[0]  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Left)  #72 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_0))[0]  #72 (line in Coconut source)
            _coconut_case_z_0 = pair[1]  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
            return Left((x, _coconut_case_z_0))  #72 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pair,)))  #73 (line in Coconut source)
        if _coconut.isinstance(pair, _coconut.abc.Sequence) and _coconut.len(pair) == 2 and _coconut.bool():  #73 (line in Coconut source)
            _coconut_case_item_1 = pair[0]  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #73 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_1))[0]  #73 (line in Coconut source)
            _coconut_case_z_1 = pair[1]  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
            return Right((y, _coconut_case_z_1))  #73 (line in Coconut source)


        raise _coconut.NotImplementedError  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('1 pair', {"pair": '(_coconut.typing.Tuple[Either, T.Any])', "return": 'Either'})  #70 (line in Coconut source)
    def _distributed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if not TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #72 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #72 (line in Coconut source)
                if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #72 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #72 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #72 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_5[1]  #72 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #72 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Left, 'Left', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #72 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_7[0]  #72 (line in Coconut source)
                                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                    _coconut_match_check_0 = True  #72 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #72 (line in Coconut source)
                                _coconut_match_check_0 = None  #72 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_6, Left, 'Left', 1, ())  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    x = _coconut_match_set_name_x  #72 (line in Coconut source)
                    z = _coconut_match_set_name_z  #72 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #72 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((Left(x), z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #72 (line in Coconut source)

                    return _coconut_tail_call_of(Left)((x, z))  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #73 (line in Coconut source)
                if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #73 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2):  #73 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[0]  #73 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_8[1]  #73 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #73 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Right, 'Right', 1)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #73 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_10[0]  #73 (line in Coconut source)
                                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                                    _coconut_match_check_0 = True  #73 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #73 (line in Coconut source)
                                _coconut_match_check_0 = None  #73 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_9, Right, 'Right', 1, ())  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    y = _coconut_match_set_name_y  #73 (line in Coconut source)
                    z = _coconut_match_set_name_z  #73 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #73 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((Right(y), z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)

                    return _coconut_tail_call_of(Right)((y, z))  #73 (line in Coconut source)



        if not _coconut_match_check_0:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _distributed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #70 (line in Coconut source)




if TYPE_CHECKING:  #76 (line in Coconut source)
    def _factored(e: Either) -> (_coconut.typing.Tuple[Either, T.Any]):  #76 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #76 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left) and _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #76 (line in Coconut source)
                pass  #76 (line in Coconut source)
            elif _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #76 (line in Coconut source)
                _coconut.match_unhandled(e)  #76 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(e))[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #76 (line in Coconut source)
                    pass  #76 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #76 (line in Coconut source)
            elif _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #76 (line in Coconut source)
                _coconut.match_unhandled(e)  #76 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(e))[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_2) == 2:  #76 (line in Coconut source)
                    pass  #76 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_2, _coconut_exhaustiveness_field_2 if not _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #76 (line in Coconut source)
            else:  #76 (line in Coconut source)
                _coconut.match_must_be_total(e)  #76 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        if _coconut.isinstance(e, Left) and _coconut.bool():  #78 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(e))[0]  #78 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #78 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #78 (line in Coconut source)
            x = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
            _coconut_case_z_2 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
            return (Left(x), _coconut_case_z_2)  #78 (line in Coconut source)
        if _coconut.isinstance(e, Right) and _coconut.bool():  #79 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(e))[0]  #79 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #79 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #79 (line in Coconut source)
            y = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)
            _coconut_case_z_3 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)
            return (Right(y), _coconut_case_z_3)  #79 (line in Coconut source)


        raise _coconut.NotImplementedError  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Either', "return": '(_coconut.typing.Tuple[Either, T.Any])'})  #76 (line in Coconut source)
    def _factored(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not _coconut_match_check_1:  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #78 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Left, 'Left', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #78 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12[0]  #78 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #78 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #78 (line in Coconut source)
                            _coconut_match_set_name_z = _coconut_match_temp_13[1]  #78 (line in Coconut source)
                            if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                _coconut_match_check_1 = True  #78 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #78 (line in Coconut source)
                        _coconut_match_check_1 = None  #78 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, Left, 'Left', 1, ())  #78 (line in Coconut source)
            if _coconut_match_check_1:  #78 (line in Coconut source)
                x = _coconut_match_set_name_x  #78 (line in Coconut source)
                z = _coconut_match_set_name_z  #78 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #78 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Left((x, z)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)

                return (Left(x), z)  #78 (line in Coconut source)

        if not _coconut_match_check_1:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #79 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Right, 'Right', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #79 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[0]  #79 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2):  #79 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_16[0]  #79 (line in Coconut source)
                            _coconut_match_set_name_z = _coconut_match_temp_16[1]  #79 (line in Coconut source)
                            if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                _coconut_match_check_1 = True  #79 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #79 (line in Coconut source)
                        _coconut_match_check_1 = None  #79 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, Right, 'Right', 1, ())  #79 (line in Coconut source)
            if _coconut_match_check_1:  #79 (line in Coconut source)
                y = _coconut_match_set_name_y  #79 (line in Coconut source)
                z = _coconut_match_set_name_z  #79 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #79 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Right((y, z)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)

                return (Right(y), z)  #79 (line in Coconut source)



        if not _coconut_match_check_1:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _factored', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #76 (line in Coconut source)




runTambara = ((lambda _coconut_obj: _coconut_obj.runTambara) if TYPE_CHECKING else _coconut.operator.attrgetter("runTambara"))  #82 (line in Coconut source)


def tambara(nat: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> Tambara:  #85 (line in Coconut source)
    """
    tambara :: Strong p => (p :-> q) -> p :-> Tambara q
    """  #88 (line in Coconut source)
    return Tambara(nat(first_(p)))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tambara)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def untambara(nat: _coconut.typing.Callable[[T.Any], Tambara], p: T.Any) -> T.Any:  #92 (line in Coconut source)
    """
    untambara :: Profunctor q => (p :-> Tambara q) -> p :-> q
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(nat(p).__biextract__)()  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untambara)  #92 (line in Coconut source)


class Pastro(_coconut.NamedTuple("Pastro", [("after", '_coconut.typing.Callable[[T.Any], T.Any]'), ("inner", 'T.Any'), ("before", '_coconut.typing.Callable[[T.Any], T.Any]')]), Rmapped):  #99 (line in Coconut source)
    """
    data Pastro p a b = forall x y z. Pastro ((y, z) -> b) (p x y) (a -> (x, z))
    -- the free Strong profunctor
    """  #103 (line in Coconut source)

    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('after', 'inner', 'before')  #99 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        after: _coconut.typing.Callable[[T.Any], T.Any]  #99 (line in Coconut source)
        inner: T.Any  #99 (line in Coconut source)
        before: _coconut.typing.Callable[[T.Any], T.Any]  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (after, inner, before,) = _coconut.data_field_getters(3)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #99 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #99 (line in Coconut source)
        __iter_getitem__ = None  #99 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Pastro:  #105 (line in Coconut source)
        return Pastro(_coconut_base_compose(self.after, (g, 0, False)), self.inner, _coconut_base_compose(f, (self.before, 0, False)))  #106 (line in Coconut source)


    def __first__(self) -> Pastro:  #108 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((self.after((y, z)), c)) for [y, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [z, c] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #110 (line in Coconut source)
        else:  #109 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #109 (line in Coconut source)
            def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #109 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut.unmatched  #109 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut.unmatched  #109 (line in Coconut source)
                    y = _coconut.unmatched  #110 (line in Coconut source)
                    z = _coconut.unmatched  #110 (line in Coconut source)
                    c = _coconut.unmatched  #110 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #109 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #109 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, (z, c)))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #109 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2)):  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, (z, c)))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_17[0]  #109 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_temp_17[1]  #109 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2)):  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, (z, c)))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_temp_18[0]  #109 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_18[1]  #109 (line in Coconut source)
                if _coconut_match_kwargs:  #109 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, (z, c)))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
                y = _coconut_match_set_name_y  #109 (line in Coconut source)
                z = _coconut_match_set_name_z  #109 (line in Coconut source)
                c = _coconut_match_set_name_c  #109 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #109 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, (z, c)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
                return (self.after((y, z)), c)  #110 (line in Coconut source)

        @_coconut_tco  #109 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #109 (line in Coconut source)
        def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #109 (line in Coconut source)
                _coconut_match_set_name_c = _coconut.unmatched  #109 (line in Coconut source)
                a = _coconut.unmatched  #112 (line in Coconut source)
                c = _coconut.unmatched  #112 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)
            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #109 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #109 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #109 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, c))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_args[0]  #109 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2)):  #109 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, c))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_19[0]  #109 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_19[1]  #109 (line in Coconut source)
            if _coconut_match_kwargs:  #109 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, c))', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
            a = _coconut_match_set_name_a  #109 (line in Coconut source)
            c = _coconut_match_set_name_c  #109 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #109 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)
            def _coconut_lambda_5(x, z):  #112 (line in Coconut source)
                return (x, (z, c))  #112 (line in Coconut source)

            return _coconut_tail_call_of((_coconut_lambda_5))(*self.before(a))  #112 (line in Coconut source)

        return Pastro(  #109 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((self.after((y, z)), c)) for [y, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [z, c] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #110 (line in Coconut source)
            self.inner,  #111 (line in Coconut source)
            (_coconut_lambda_4))  #112 (line in Coconut source)


    @_coconut_tco  #115 (line in Coconut source)
    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Pastro:  #115 (line in Coconut source)
        return _coconut_tail_call_of((self)._replace)(  #115 (line in Coconut source)
            inner=nat(self.inner))  #116 (line in Coconut source)


    @staticmethod  #119 (line in Coconut source)
    def __bireturn__(p: T.Any) -> Pastro:  #120 (line in Coconut source)
        return Pastro(_coconut.operator.itemgetter((0)), p, _with_unit)  #120 (line in Coconut source)


    def __bibind__(self, func: _coconut.typing.Callable[[T.Any], Pastro]) -> Pastro:  #122 (line in Coconut source)
        _coconut_where_inside_0 = func(self.inner)  #130 (line in Coconut source)

        if TYPE_CHECKING:  #123 (line in Coconut source)
            _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(self.after((_coconut_where_inside_0.after((d, g)), f))) for [d, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [f, g] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #124 (line in Coconut source)
        else:  #123 (line in Coconut source)
            @_coconut_tco  #123 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #123 (line in Coconut source)
            def _coconut_lambda_6(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
                if TYPE_CHECKING:  #123 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut.unmatched  #123 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut.unmatched  #123 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut.unmatched  #123 (line in Coconut source)
                    d = _coconut.unmatched  #124 (line in Coconut source)
                    f = _coconut.unmatched  #124 (line in Coconut source)
                    g = _coconut.unmatched  #124 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #123 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #123 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #123 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((d, (f, g)))', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #123 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #123 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((d, (f, g)))', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_20[0]  #123 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_temp_20[1]  #123 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2)):  #123 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((d, (f, g)))', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_21[0]  #123 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_21[1]  #123 (line in Coconut source)
                if _coconut_match_kwargs:  #123 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((d, (f, g)))', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)
                d = _coconut_match_set_name_d  #123 (line in Coconut source)
                f = _coconut_match_set_name_f  #123 (line in Coconut source)
                g = _coconut_match_set_name_g  #123 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #123 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((d, (f, g)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #123 (line in Coconut source)
                return _coconut_tail_call_of(self.after)((_coconut_where_inside_0.after((d, g)), f))  #124 (line in Coconut source)

        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                a = _coconut.typing.cast(_coconut.typing.Any, None)  #123 (line in Coconut source)
            else:  #123 (line in Coconut source)
                try: a = _coconut_lambda_locals_0['a'] if 'a' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #123 (line in Coconut source)
                except _coconut.NameError: pass  #123 (line in Coconut source)
            @_coconut_tco  #123 (line in Coconut source)
            def _coconut_lambda_7(b, f):  #126 (line in Coconut source)
                def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #123 (line in Coconut source)
                    if TYPE_CHECKING:  #123 (line in Coconut source)
                        a = _coconut.typing.cast(_coconut.typing.Any, None)  #123 (line in Coconut source)
                    else:  #126 (line in Coconut source)
                        try: a = _coconut_lambda_locals_1['a'] if 'a' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #126 (line in Coconut source)
                        except _coconut.NameError: pass  #126 (line in Coconut source)
                    def _coconut_lambda_8(c, g):  #126 (line in Coconut source)
                        return (c, (f, g))  #126 (line in Coconut source)

                    return _coconut_lambda_8  #126 (line in Coconut source)
                return _coconut_tail_call_of((_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: a, )))))(*_coconut_where_inside_0.before(b))  #126 (line in Coconut source)

            return _coconut_lambda_7  #126 (line in Coconut source)
        return Pastro(  #123 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(self.after((_coconut_where_inside_0.after((d, g)), f))) for [d, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [f, g] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)),  #124 (line in Coconut source)
            _coconut_where_inside_0.inner,  #125 (line in Coconut source)
            lambda a: (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: a, ))))(  #126 (line in Coconut source)
                *self.before(a)))  #127 (line in Coconut source)


    @staticmethod  #132 (line in Coconut source)
    def __unit__(p: T.Any) -> Tambara:  #133 (line in Coconut source)
        return Tambara(Pastro(ident, p, ident))  #133 (line in Coconut source)


    @_coconut_tco  #135 (line in Coconut source)
    def __counit__(self) -> T.Any:  #135 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(self.before, self.after, self.inner.runTambara)  #135 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('after', 'inner', 'before'))  #135 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def pastro(nat: _coconut.typing.Callable[[T.Any], T.Any], p: Pastro) -> T.Any:  #138 (line in Coconut source)
    """
    pastro :: Strong q => (p :-> q) -> Pastro p :-> q
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(dimap)(p.before, p.after, first_(nat(p.inner)))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pastro)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def unpastro(nat: _coconut.typing.Callable[[Pastro], T.Any], p: T.Any) -> T.Any:  #145 (line in Coconut source)
    """
    unpastro :: (Pastro p :-> q) -> p :-> q
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(nat)(Pastro.__bireturn__(p))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpastro)  #145 (line in Coconut source)


class Cotambara(_coconut.NamedTuple("Cotambara", [("nat", '_coconut.typing.Callable[[T.Any], T.Any]'), ("inner", 'T.Any')]), Within, Rmapped):  #152 (line in Coconut source)
    """
    data Cotambara q a b = forall r. Costrong r => Cotambara (r :-> q) (r a b)
    -- the cofree Costrong profunctor
    """  #156 (line in Coconut source)

    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('nat', 'inner')  #152 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #152 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #152 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        nat: _coconut.typing.Callable[[T.Any], T.Any]  #152 (line in Coconut source)
        inner: T.Any  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nat, inner,) = _coconut.data_field_getters(2)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #152 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #152 (line in Coconut source)
        __iter_getitem__ = None  #152 (line in Coconut source)

    def __within__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Cotambara:  #158 (line in Coconut source)
        return Cotambara(  #158 (line in Coconut source)
            self.nat, func(self.inner))  #159 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Cotambara:  #162 (line in Coconut source)
        return Cotambara(  #162 (line in Coconut source)
            _coconut_base_compose(self.nat, (nat, 0, False)), self.inner)  #163 (line in Coconut source)


    @_coconut_tco  #166 (line in Coconut source)
    def __biextract__(self) -> T.Any:  #166 (line in Coconut source)
        return _coconut_tail_call_of(self.nat)(self.inner)  #166 (line in Coconut source)


    def __biextend__(self, func: _coconut.typing.Callable[[Cotambara], T.Any]) -> Cotambara:  #168 (line in Coconut source)
        return Cotambara(func, self)  #168 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nat', 'inner'))  #168 (line in Coconut source)

def cotambara(nat: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> Cotambara:  #171 (line in Coconut source)
    """
    cotambara :: Costrong p => (p :-> q) -> p :-> Cotambara q
    """  #174 (line in Coconut source)
    return Cotambara(nat, p)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cotambara)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def uncotambara(nat: _coconut.typing.Callable[[T.Any], Cotambara], p: T.Any) -> T.Any:  #178 (line in Coconut source)
    """
    uncotambara :: Profunctor q => (p :-> Cotambara q) -> p :-> q
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(nat(p).__biextract__)()  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncotambara)  #178 (line in Coconut source)


class Copastro(_coconut.NamedTuple("Copastro", [("runCopastro", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]')]), Within, Rmapped, Wrapper):  #185 (line in Coconut source)
    """
    newtype Copastro p a b = Copastro {runCopastro :: forall r. Costrong r => (forall x y. p x y -> r x y) -> r a b}
    -- the free Costrong profunctor
    """  #189 (line in Coconut source)

    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ('runCopastro',)  #185 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #185 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #185 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        runCopastro: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCopastro,) = _coconut.data_field_getters(1)  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #185 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #185 (line in Coconut source)
        __iter_getitem__ = None  #185 (line in Coconut source)

    def __within__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Copastro:  #191 (line in Coconut source)
        return Copastro(  #191 (line in Coconut source)
            _coconut_base_compose(self.runCopastro, (func, 0, False)))  #192 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Copastro:  #195 (line in Coconut source)
        return Copastro(  #195 (line in Coconut source)
            lambda n: self.runCopastro(_coconut_base_compose(nat, (n, 0, False))))  #196 (line in Coconut source)


    @staticmethod  #199 (line in Coconut source)
    def __bireturn__(p: T.Any) -> Copastro:  #200 (line in Coconut source)
        return Copastro(lambda n: n(p))  #200 (line in Coconut source)


    def __bibind__(self, func: _coconut.typing.Callable[[T.Any], Copastro]) -> Copastro:  #202 (line in Coconut source)
        return Copastro(lambda n: self.runCopastro(lambda x: func(x).runCopastro(n)))  #203 (line in Coconut source)


    @staticmethod  #205 (line in Coconut source)
    def __unit__(p: T.Any) -> Cotambara:  #206 (line in Coconut source)
        return Cotambara(ident, Copastro.__bireturn__(p))  #206 (line in Coconut source)


    @_coconut_tco  #208 (line in Coconut source)
    def __counit__(self) -> T.Any:  #208 (line in Coconut source)
        return _coconut_tail_call_of(self.runCopastro(ident).__biextract__)()  #208 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runCopastro',))  #208 (line in Coconut source)

runCopastro = ((lambda _coconut_obj: _coconut_obj.runCopastro) if TYPE_CHECKING else _coconut.operator.attrgetter("runCopastro"))  #211 (line in Coconut source)


__all__ = [  #214 (line in Coconut source)
    "first_",  #215 (line in Coconut source)
    "second_",  #216 (line in Coconut source)
    "uncurry_",  #217 (line in Coconut source)
    "strong",  #218 (line in Coconut source)
    "Tambara",  #219 (line in Coconut source)
    "runTambara",  #220 (line in Coconut source)
    "tambara",  #221 (line in Coconut source)
    "untambara",  #222 (line in Coconut source)
    "Pastro",  #223 (line in Coconut source)
    "pastro",  #224 (line in Coconut source)
    "unpastro",  #225 (line in Coconut source)
    "unfirst",  #226 (line in Coconut source)
    "unsecond",  #227 (line in Coconut source)
    "Cotambara",  #228 (line in Coconut source)
    "cotambara",  #229 (line in Coconut source)
    "uncotambara",  #230 (line in Coconut source)
    "Copastro",  #231 (line in Coconut source)
    "runCopastro"]  #232 (line in Coconut source)
