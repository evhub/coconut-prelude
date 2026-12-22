#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbc25b8c9

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../prelude-source/Control/Applicative/Free.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Applicative.Free (the free package): free applicatives, for
programs whose instructions don't depend on each other's results, so that
they can be inspected (runAp_, effects) before they're run, or run at once.

    data Field(name, parse)

    config = Config `fmap` liftAp(Field("host", str)) `ap` liftAp(Field("port", int))

    runAp_(f => [f.name], config) == ["host", "port"]
    runAp(f => lookupEnv(f.name) |> fmap$(m => f.parse(m.x)), config)  # in IO
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import mconcat  #16 (line in Coconut source)
from prelude.base.classes import asTypeOf  #16 (line in Coconut source)
from prelude.base.foldable import sequenceA  #17 (line in Coconut source)
from prelude.base.types import error  #18 (line in Coconut source)


class _coconut_union__Code(_coconut.union_base):  #21 (line in Coconut source)
    """
    A free applicative, as a tree of applications. It's run by flattening
    it into its instructions in postfix order, so it can be any depth.
    """  #25 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Push], _coconut.typing.Type[_Effect], _coconut.typing.Type[_Apply], _coconut.typing.Type[_Program], _coconut.typing.Type[_Call]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Code]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('_Push', '_Effect', '_Apply', '_Program', '_Call')  #21 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Code'))(_coconut_union__Code)  #21 (line in Coconut source)
class _Push(_coconut_union__Code, _coconut.typing.NamedTuple("_Push", [("x", 'T.Any')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('x',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        x: T.Any  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #26 (line in Coconut source)
class _Effect(_coconut_union__Code, _coconut.typing.NamedTuple("_Effect", [("fx", 'T.Any')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('fx',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        fx: T.Any  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fx,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fx',))  #27 (line in Coconut source)
class _Apply(_coconut_union__Code, _coconut.typing.NamedTuple("_Apply", [("func", '_Code'), ("arg", '_Code')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('func', 'arg')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        func: _Code  #28 (line in Coconut source)
        arg: _Code  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, arg,) = _coconut.data_field_getters(2)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'arg'))  #28 (line in Coconut source)
class _Program(_coconut_union__Code, _coconut.typing.NamedTuple("_Program", [("code", '_coconut.typing.Sequence[T.Any]')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('code',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        code: _coconut.typing.Sequence[T.Any]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code',))  #29 (line in Coconut source)
class _Call(_coconut_union__Code, _coconut.collections.namedtuple("_Call", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)



if TYPE_CHECKING:  #21 (line in Coconut source)
    _Code = _Push | _Effect | _Apply | _Program | _Call  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union__Code.__union_variants__ = (_Push, _Effect, _Apply, _Program, _Call)  #21 (line in Coconut source)
    _coconut_union__Code.__union__ = _coconut_union__Code  #21 (line in Coconut source)
    _Code = _coconut_union__Code  #21 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    _Stack: _coconut.typing.TypeAlias = 'T.Tuple[T.Any, ...]'  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #33 (line in Coconut source)



if TYPE_CHECKING:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def _next_instruction(codes: _Stack) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Stack])]:  #36 (line in Coconut source)
        """The first instruction of a stack of codes, and the codes left."""  #36 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    @_coconut_match_params('0 codes', {"codes": '_Stack', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Stack])]'})  #37 (line in Coconut source)
    def _next_instruction(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)
        """The first instruction of a stack of codes, and the codes left."""  #36 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #36 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #36 (line in Coconut source)
        while True:  #36 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #36 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #36 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #36 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #36 (line in Coconut source)
            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
                _coconut_match_set_name_codes = _coconut_sentinel  #39 (line in Coconut source)
                if TYPE_CHECKING:  #39 (line in Coconut source)
                    codes = _coconut_sentinel  #39 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("codes" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("codes")  #39 (line in Coconut source)
                    _coconut_match_set_name_codes = _coconut_match_temp_0  #39 (line in Coconut source)
                    if not _coconut_match_kwargs:  #39 (line in Coconut source)
                        _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    if _coconut_match_set_name_codes is not _coconut_sentinel:  #39 (line in Coconut source)
                        codes = _coconut_match_set_name_codes  #39 (line in Coconut source)
                if _coconut_match_check_0 and not (not codes):  #39 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

                if _coconut_match_check_0:  #39 (line in Coconut source)

                        if TYPE_CHECKING:  #39 (line in Coconut source)
                            assert not codes  #39 (line in Coconut source)
                        return None  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #40 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
                    _coconut_match_temp_1 = False  #40 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #40 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_sentinel  #40 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #40 (line in Coconut source)
                    if TYPE_CHECKING:  #40 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                        func = _coconut_sentinel  #40 (line in Coconut source)
                        arg = _coconut_sentinel  #40 (line in Coconut source)
                        rest = _coconut_sentinel  #40 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #40 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #40 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)  #40 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2[0]  #40 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_2[1]  #40 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_3, _Apply):  #40 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, _Apply, '_Apply', 2)  #40 (line in Coconut source)
                                if _coconut_match_temp_4 is not None:  #40 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_4[0]  #40 (line in Coconut source)
                                    _coconut_match_set_name_arg = _coconut_match_temp_4[1]  #40 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                        _coconut_match_check_0 = True  #40 (line in Coconut source)
                    if _coconut_match_check_0:  #40 (line in Coconut source)
                        if _coconut_match_set_name_func is not _coconut_sentinel:  #40 (line in Coconut source)
                            func = _coconut_match_set_name_func  #40 (line in Coconut source)
                        if _coconut_match_set_name_arg is not _coconut_sentinel:  #40 (line in Coconut source)
                            arg = _coconut_match_set_name_arg  #40 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #40 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #40 (line in Coconut source)
                    if _coconut_match_check_0 and (_coconut_match_temp_1):  #40 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_instruction:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #40 (line in Coconut source)

                if _coconut_match_check_0:  #40 (line in Coconut source)

                        try:  #40 (line in Coconut source)
                            _coconut_tre_check_0 = _next_instruction is _coconut_recursive_func_0  #40 (line in Coconut source)
                        except _coconut.NameError:  #40 (line in Coconut source)
                            _coconut_tre_check_0 = False  #40 (line in Coconut source)
                        if _coconut_tre_check_0:  #40 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0((func, (arg, (_Call(), rest))))  #40 (line in Coconut source)
                            continue  #40 (line in Coconut source)
                        else:  #40 (line in Coconut source)
                            return _coconut_tail_call_of(_next_instruction)((func, (arg, (_Call(), rest))))  #40 (line in Coconut source)


            if not _coconut_match_check_0:  #41 (line in Coconut source)
                if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 2):  #41 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
                    _coconut_match_temp_5 = False  #41 (line in Coconut source)
                    _coconut_match_set_name_code = _coconut_sentinel  #41 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #41 (line in Coconut source)
                    if TYPE_CHECKING:  #41 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #41 (line in Coconut source)
                        code = _coconut_sentinel  #41 (line in Coconut source)
                        rest = _coconut_sentinel  #41 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[0]  #41 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #41 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)  #41 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_6[0]  #41 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_6[1]  #41 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_7, _Program):  #41 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, _Program, '_Program', 1)  #41 (line in Coconut source)
                                if _coconut_match_temp_8 is not None:  #41 (line in Coconut source)
                                    _coconut_match_set_name_code = _coconut_match_temp_8[0]  #41 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                        _coconut_match_check_0 = True  #41 (line in Coconut source)
                    if _coconut_match_check_0:  #41 (line in Coconut source)
                        if _coconut_match_set_name_code is not _coconut_sentinel:  #41 (line in Coconut source)
                            code = _coconut_match_set_name_code  #41 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #41 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #41 (line in Coconut source)
                    if _coconut_match_check_0 and (_coconut_match_temp_5):  #41 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_instruction:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #41 (line in Coconut source)

                if _coconut_match_check_0:  #41 (line in Coconut source)

                        return _coconut_tail_call_of(_next_instruction)(reduce(lambda codes, c: (c, codes), reversed(code), rest))  #41 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
                _coconut_match_set_name_codes = _coconut_sentinel  #42 (line in Coconut source)
                if TYPE_CHECKING:  #42 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #42 (line in Coconut source)
                    codes = _coconut_sentinel  #42 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("codes" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("codes")  #42 (line in Coconut source)
                    _coconut_match_set_name_codes = _coconut_match_temp_9  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    if _coconut_match_set_name_codes is not _coconut_sentinel:  #42 (line in Coconut source)
                        codes = _coconut_match_set_name_codes  #42 (line in Coconut source)

                if _coconut_match_check_0:  #42 (line in Coconut source)

                        return (codes[0], codes[1])  #42 (line in Coconut source)



            if _coconut_match_check_0 is False:  #36 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _next_instruction:', _coconut_match_args)  #36 (line in Coconut source)
            return None  #36 (line in Coconut source)

    _coconut_recursive_func_0 = _next_instruction  #36 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #53 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields_Ap(_coconut.typing.Tuple['_Code'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
        __match_args__ = ('code',)  #45 (line in Coconut source)
        def __new__(cls, code: '_Code') -> 'Ap[_coconut.typing.Any]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def code(self) -> '_Code':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields_Ap(_coconut.typing.NamedTuple("Ap", [("code", '_Code')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class Ap(_coconut_data_fields_Ap[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
    """
    data Ap f a
    -- build one from liftAp, pure, fmap, and ap (or traverse, ...)
    """  #49 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('code',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        code: _Code  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

    @staticmethod  #50 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Ap[_coconut_typevar_B_0]:  #51 (line in Coconut source)
        return Ap(_Push(x))  #51 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Ap[_coconut_typevar_B_1]:  #53 (line in Coconut source)
        return Ap(_Apply(_Push(func), self.code))  #53 (line in Coconut source)


    def __ap__(self, other: T.Any) -> Ap[T.Any]:  #55 (line in Coconut source)
        return Ap(_Apply(self.code, ((asTypeOf)(other, self)).code))  #55 (line in Coconut source)


    def __repr__(self) -> str:  #57 (line in Coconut source)
        return "<Ap of {_coconut_format_0!r}>".format(_coconut_format_0=(effects(self)))  #57 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code',))  #57 (line in Coconut source)

_nullAp: Ap[T.Any] = Ap(_Push(()))  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


def _program(m: T.Any) -> T.Tuple[T.Any, ...]:  #63 (line in Coconut source)
    return (tuple)(unfold(_next_instruction, (((asTypeOf)(m, _nullAp)).code, ())))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_program)  #63 (line in Coconut source)


if TYPE_CHECKING:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def _execute(state: (_coconut.typing.Tuple[_Stack, _Stack]), instruction: T.Any) -> (_coconut.typing.Tuple[_Stack, _Stack]):  #66 (line in Coconut source)
        """Runs an instruction on (the stack of values, the effects' results that are left)."""  #66 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    @_coconut_match_params('0 state, instruction', {"state": '(_coconut.typing.Tuple[_Stack, _Stack])', "instruction": 'T.Any', "return": '(_coconut.typing.Tuple[_Stack, _Stack])'})  #67 (line in Coconut source)
    def _execute(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)
        """Runs an instruction on (the stack of values, the effects' results that are left)."""  #66 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #66 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #66 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #66 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #66 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #66 (line in Coconut source)
        if not _coconut_match_check_1:  #69 (line in Coconut source)
            if not TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 2)  #69 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if _coconut_case_fact_0 else -1  #69 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and _coconut_case_fact_1 == 2 and (_coconut.isinstance(_coconut_match_args[1], _Push)):  #69 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #69 (line in Coconut source)
                _coconut_match_temp_10 = False  #69 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_sentinel  #69 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_sentinel  #69 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #69 (line in Coconut source)
                if TYPE_CHECKING:  #69 (line in Coconut source)
                    stack = _coconut_sentinel  #69 (line in Coconut source)
                    results = _coconut_sentinel  #69 (line in Coconut source)
                    x = _coconut_sentinel  #69 (line in Coconut source)
                if _coconut_match_args_len == 2:  #69 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #69 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #69 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2) and (_coconut.isinstance(_coconut_match_temp_12, _Push)):  #69 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)  #69 (line in Coconut source)
                        _coconut_match_set_name_stack = _coconut_match_temp_11[0]  #69 (line in Coconut source)
                        _coconut_match_set_name_results = _coconut_match_temp_11[1]  #69 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, _Push, '_Push', 1)  #69 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #69 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #69 (line in Coconut source)
                            if not _coconut_match_kwargs:  #69 (line in Coconut source)
                                _coconut_match_check_1 = True  #69 (line in Coconut source)
                if _coconut_match_check_1:  #69 (line in Coconut source)
                    if _coconut_match_set_name_stack is not _coconut_sentinel:  #69 (line in Coconut source)
                        stack = _coconut_match_set_name_stack  #69 (line in Coconut source)
                    if _coconut_match_set_name_results is not _coconut_sentinel:  #69 (line in Coconut source)
                        results = _coconut_match_set_name_results  #69 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #69 (line in Coconut source)
                        x = _coconut_match_set_name_x  #69 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_10):  #69 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _execute:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)

            if _coconut_match_check_1:  #69 (line in Coconut source)

                    return ((x, stack), results)  #69 (line in Coconut source)

        if not _coconut_match_check_1:  #70 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and _coconut_case_fact_1 == 2 and (_coconut.isinstance(_coconut_match_args[1], _Effect)):  #70 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #70 (line in Coconut source)
                _coconut_match_temp_14 = False  #70 (line in Coconut source)
                _coconut_match_temp_15 = False  #70 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_sentinel  #70 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #70 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_sentinel  #70 (line in Coconut source)
                if TYPE_CHECKING:  #70 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #70 (line in Coconut source)
                    stack = _coconut_sentinel  #70 (line in Coconut source)
                    y = _coconut_sentinel  #70 (line in Coconut source)
                    results = _coconut_sentinel  #70 (line in Coconut source)
                if _coconut_match_args_len == 2:  #70 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #70 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #70 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2) and (_coconut.isinstance(_coconut_match_temp_17, _Effect)):  #70 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)  #70 (line in Coconut source)
                        _coconut_match_set_name_stack = _coconut_match_temp_16[0]  #70 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_16[1]  #70 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_17, _Effect, '_Effect', 1)  #70 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_18, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 2) and (_coconut_match_temp_19 is not None):  #70 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)  #70 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_18[0]  #70 (line in Coconut source)
                            _coconut_match_set_name_results = _coconut_match_temp_18[1]  #70 (line in Coconut source)
                            if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                _coconut_match_check_1 = True  #70 (line in Coconut source)
                if _coconut_match_check_1:  #70 (line in Coconut source)
                    if _coconut_match_set_name_stack is not _coconut_sentinel:  #70 (line in Coconut source)
                        stack = _coconut_match_set_name_stack  #70 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #70 (line in Coconut source)
                        y = _coconut_match_set_name_y  #70 (line in Coconut source)
                    if _coconut_match_set_name_results is not _coconut_sentinel:  #70 (line in Coconut source)
                        results = _coconut_match_set_name_results  #70 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_14 or _coconut_match_temp_15):  #70 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _execute:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #70 (line in Coconut source)

            if _coconut_match_check_1:  #70 (line in Coconut source)

                    return ((y, stack), results)  #70 (line in Coconut source)

        if not _coconut_match_check_1:  #71 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and _coconut_case_fact_1 == 2 and (_coconut.isinstance(_coconut_match_args[1], _Call)):  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #71 (line in Coconut source)
                _coconut_match_temp_20 = False  #71 (line in Coconut source)
                _coconut_match_temp_21 = False  #71 (line in Coconut source)
                _coconut_match_temp_22 = False  #71 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #71 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #71 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_sentinel  #71 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_sentinel  #71 (line in Coconut source)
                if TYPE_CHECKING:  #71 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #71 (line in Coconut source)
                    x = _coconut_sentinel  #71 (line in Coconut source)
                    func = _coconut_sentinel  #71 (line in Coconut source)
                    stack = _coconut_sentinel  #71 (line in Coconut source)
                    results = _coconut_sentinel  #71 (line in Coconut source)
                if _coconut_match_args_len == 2:  #71 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #71 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #71 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2) and (_coconut.isinstance(_coconut_match_temp_24, _Call)):  #71 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)  #71 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_23[0]  #71 (line in Coconut source)
                        _coconut_match_set_name_results = _coconut_match_temp_23[1]  #71 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_24, _Call, '_Call', 0)  #71 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_25, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2) and (_coconut_match_temp_26 is not None):  #71 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)  #71 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_25[0]  #71 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_temp_25[1]  #71 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_27, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 2):  #71 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)  #71 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_27[0]  #71 (line in Coconut source)
                                _coconut_match_set_name_stack = _coconut_match_temp_27[1]  #71 (line in Coconut source)
                                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                    _coconut_match_check_1 = True  #71 (line in Coconut source)
                if _coconut_match_check_1:  #71 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #71 (line in Coconut source)
                        x = _coconut_match_set_name_x  #71 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #71 (line in Coconut source)
                        func = _coconut_match_set_name_func  #71 (line in Coconut source)
                    if _coconut_match_set_name_stack is not _coconut_sentinel:  #71 (line in Coconut source)
                        stack = _coconut_match_set_name_stack  #71 (line in Coconut source)
                    if _coconut_match_set_name_results is not _coconut_sentinel:  #71 (line in Coconut source)
                        results = _coconut_match_set_name_results  #71 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_20 or _coconut_match_temp_21 or _coconut_match_temp_22):  #71 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _execute:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #71 (line in Coconut source)

            if _coconut_match_check_1:  #71 (line in Coconut source)

                    return ((func(x), stack), results)  #71 (line in Coconut source)

        if not _coconut_match_check_1:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_sentinel  #72 (line in Coconut source)
            _coconut_match_set_name_instruction = _coconut_sentinel  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #72 (line in Coconut source)
                state = _coconut_sentinel  #72 (line in Coconut source)
                instruction = _coconut_sentinel  #72 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("instruction" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #72 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("instruction")  #72 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_28  #72 (line in Coconut source)
                _coconut_match_set_name_instruction = _coconut_match_temp_29  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_1 = True  #72 (line in Coconut source)
            if _coconut_match_check_1:  #72 (line in Coconut source)
                if _coconut_match_set_name_state is not _coconut_sentinel:  #72 (line in Coconut source)
                    state = _coconut_match_set_name_state  #72 (line in Coconut source)
                if _coconut_match_set_name_instruction is not _coconut_sentinel:  #72 (line in Coconut source)
                    instruction = _coconut_match_set_name_instruction  #72 (line in Coconut source)

            if _coconut_match_check_1:  #72 (line in Coconut source)

                    return _coconut_tail_call_of(error)("bad free applicative instruction: {_coconut_format_0}".format(_coconut_format_0=(instruction)))  #72 (line in Coconut source)



        if _coconut_match_check_1 is False:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _execute:', _coconut_match_args)  #66 (line in Coconut source)




def _finish(program: T.Tuple[T.Any, ...], results: _coconut.typing.Sequence[T.Any]) -> T.Any:  #75 (line in Coconut source)
    return reduce(_execute, program, ((), reduce(lambda rest, y: (y, rest), reversed(results), ())))[0][0]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finish)  #75 (line in Coconut source)


def liftAp(fx: T.Any) -> Ap[T.Any]:  #79 (line in Coconut source)
    """
    liftAp :: f a -> Ap f a
    -- the program of the one instruction fx
    """  #83 (line in Coconut source)
    return Ap(_Effect(fx))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftAp)  #79 (line in Coconut source)


def effects(m: T.Any) -> T.List[T.Any]:  #87 (line in Coconut source)
    """
    effects :: Ap f a -> [f _]
    -- m's instructions, in order (runAp_(fx => [fx], m) in Haskell)
    """  #91 (line in Coconut source)
    return [c.fx for c in _program(m) if (isinstance)(c, _Effect)]  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(effects)  #87 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def runAp(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #95 (line in Coconut source)
    """
    runAp :: Applicative g => (forall x. f x -> g x) -> Ap f a -> g a
    -- interprets each instruction with nat, an applicative action of g
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(_finish, _program(m)), sequenceA([nat(fx) for fx in effects(m)]))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAp)  #95 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def runAp_(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    runAp_ :: Monoid m => (forall a. f a -> m) -> Ap f b -> m
    -- combines what func says about each instruction, without running it
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)((map)(func, effects(m)))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAp_)  #103 (line in Coconut source)


def hoistAp(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> Ap[T.Any]:  #111 (line in Coconut source)
    """
    hoistAp :: (forall a. f a -> g a) -> Ap f b -> Ap g b
    -- translates every instruction with nat
    """  #115 (line in Coconut source)
    return Ap(_Program(tuple((_Effect(nat(c.fx)) if (isinstance)(c, _Effect) else c for c in _program(m)))))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistAp)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def retractAp(m: T.Any) -> T.Any:  #119 (line in Coconut source)
    """
    retractAp :: Applicative f => Ap f a -> f a
    -- runs a program whose instructions are themselves actions
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(runAp)(ident, m)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retractAp)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def iterAp(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #127 (line in Coconut source)
    """
    iterAp :: Functor g => (g a -> a) -> Ap g a -> a
    -- alg gets each instruction, holding the final results that its own
    --  results lead to
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(_iter_ap)(alg, _program(m), tuple(effects(m)), ())  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterAp)  #127 (line in Coconut source)


if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def _iter_ap(alg: _coconut.typing.Callable[[T.Any], T.Any], program: T.Tuple[T.Any, ...], fxs: T.Tuple[T.Any, ...], done: T.Tuple[T.Any, ...]) -> T.Any:  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params('3 alg, program, fxs, done', {"alg": '_coconut.typing.Callable[[T.Any], T.Any]', "program": 'T.Tuple[T.Any, ...]', "fxs": 'T.Tuple[T.Any, ...]', "done": 'T.Tuple[T.Any, ...]', "return": 'T.Any'})  #137 (line in Coconut source)
    def _iter_ap(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #136 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #136 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #136 (line in Coconut source)
        if TYPE_CHECKING:  #136 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #136 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #136 (line in Coconut source)
        if not _coconut_match_check_2:  #138 (line in Coconut source)
            if TYPE_CHECKING or ((3 <= _coconut_match_args_len <= 4)) and ((_coconut.isinstance(_coconut_match_args[2], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[2]) == 0):  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
                _coconut_match_temp_30 = False  #138 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_sentinel  #138 (line in Coconut source)
                _coconut_match_set_name_program = _coconut_sentinel  #138 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #138 (line in Coconut source)
                if TYPE_CHECKING:  #138 (line in Coconut source)
                    alg = _coconut_sentinel  #138 (line in Coconut source)
                    program = _coconut_sentinel  #138 (line in Coconut source)
                    done = _coconut_sentinel  #138 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("alg" not in _coconut_match_kwargs) and ("program" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                    _coconut_match_set_name_alg = _coconut_match_args[0]  #138 (line in Coconut source)
                    _coconut_match_set_name_program = _coconut_match_args[1]  #138 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2]  #138 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #138 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_31, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_31) == 0):  #138 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)  #138 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_32  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_2 = True  #138 (line in Coconut source)
                if _coconut_match_check_2:  #138 (line in Coconut source)
                    if _coconut_match_set_name_alg is not _coconut_sentinel:  #138 (line in Coconut source)
                        alg = _coconut_match_set_name_alg  #138 (line in Coconut source)
                    if _coconut_match_set_name_program is not _coconut_sentinel:  #138 (line in Coconut source)
                        program = _coconut_match_set_name_program  #138 (line in Coconut source)
                    if _coconut_match_set_name_done is not _coconut_sentinel:  #138 (line in Coconut source)
                        done = _coconut_match_set_name_done  #138 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_30):  #138 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _iter_ap:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #138 (line in Coconut source)

            if _coconut_match_check_2:  #138 (line in Coconut source)

                    return _coconut_tail_call_of(_finish)(program, done)  #138 (line in Coconut source)

        if not _coconut_match_check_2:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
            _coconut_match_temp_33 = False  #139 (line in Coconut source)
            _coconut_match_set_name_alg = _coconut_sentinel  #139 (line in Coconut source)
            _coconut_match_set_name_program = _coconut_sentinel  #139 (line in Coconut source)
            _coconut_match_set_name_fx = _coconut_sentinel  #139 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #139 (line in Coconut source)
            _coconut_match_set_name_done = _coconut_sentinel  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #139 (line in Coconut source)
                alg = _coconut_sentinel  #139 (line in Coconut source)
                program = _coconut_sentinel  #139 (line in Coconut source)
                fx = _coconut_sentinel  #139 (line in Coconut source)
                rest = _coconut_sentinel  #139 (line in Coconut source)
                done = _coconut_sentinel  #139 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("alg" not in _coconut_match_kwargs) and ("program" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable):  #139 (line in Coconut source)
                    _coconut_match_set_name_alg = _coconut_match_args[0]  #139 (line in Coconut source)
                    _coconut_match_set_name_program = _coconut_match_args[1]  #139 (line in Coconut source)
                    _coconut_match_temp_33 = not (_coconut.isinstance(_coconut_match_args[2], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence)) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types)  #139 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut.list(_coconut_match_args[2])  #139 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #139 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_34) >= 1:  #139 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_34[0]  #139 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_35  #139 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_34[1:]  #139 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_36  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_2 = True  #139 (line in Coconut source)
            if _coconut_match_check_2:  #139 (line in Coconut source)
                if _coconut_match_set_name_alg is not _coconut_sentinel:  #139 (line in Coconut source)
                    alg = _coconut_match_set_name_alg  #139 (line in Coconut source)
                if _coconut_match_set_name_program is not _coconut_sentinel:  #139 (line in Coconut source)
                    program = _coconut_match_set_name_program  #139 (line in Coconut source)
                if _coconut_match_set_name_fx is not _coconut_sentinel:  #139 (line in Coconut source)
                    fx = _coconut_match_set_name_fx  #139 (line in Coconut source)
                if _coconut_match_set_name_rest is not _coconut_sentinel:  #139 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #139 (line in Coconut source)
                if _coconut_match_set_name_done is not _coconut_sentinel:  #139 (line in Coconut source)
                    done = _coconut_match_set_name_done  #139 (line in Coconut source)
            if _coconut_match_check_2 and (_coconut_match_temp_33):  #139 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _iter_ap:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #139 (line in Coconut source)

            if _coconut_match_check_2:  #139 (line in Coconut source)

                    return _coconut_tail_call_of(alg)(fmap(lambda y: _iter_ap(alg, program, tuple(rest), done + (y,)), fx))  #139 (line in Coconut source)



        if _coconut_match_check_2 is False:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _iter_ap:', _coconut_match_args)  #136 (line in Coconut source)




__all__ = ["Ap", "liftAp", "effects", "runAp", "runAp_", "hoistAp", "retractAp", "iterAp"]  #142 (line in Coconut source)
