#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x63b1c34a

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Free.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Free (the free package): the free monad transformer,
programs of instructions from a functor f (see Control.Monad.Free) that can
also run actions of a monad m in between.

    @do
    async def ask_name():
        await lift(putStrLn("Hi!"))
        name = await liftF(Prompt("Name? ", ident))
        return pure(name)

    iterT(alg, ask_name())  # where alg runs a Prompt in IO

runFreeT(m) runs m up to its next instruction: it gives an action of m whose
result is Pure(x) if the program finished, or Free(fx) if it got to the
instruction fx, whose fields hold the rest of the program.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.base.types import either  #21 (line in Coconut source)
from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.classes import fmapConst  #22 (line in Coconut source)
from prelude.base.classes import Monadic  #22 (line in Coconut source)
from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.classes import bind  #22 (line in Coconut source)
from prelude.base.classes import join  #22 (line in Coconut source)
from prelude.base.classes import lift  #22 (line in Coconut source)
from prelude.base.classes import liftIO  #22 (line in Coconut source)
from prelude.base.classes import asActionOf  #22 (line in Coconut source)
from prelude.base.classes import asTypeOf  #22 (line in Coconut source)
from prelude.base.classes import DeferredBind  #22 (line in Coconut source)
from prelude.base.classes import Pure as _PurePlaceholder  #22 (line in Coconut source)
from prelude.base.foldable import traverse  #36 (line in Coconut source)
from prelude.base.trampoline import Bind  #37 (line in Coconut source)
import prelude.Control.Monad.Free as _F  #38 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #39 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #39 (line in Coconut source)


class _coconut_union_FreeF(_coconut.union_base):  #42 (line in Coconut source)
    """
    data FreeF f a b = Pure a | Free (f b)
    -- the base functor of Free: a finished program, or an instruction
    """  #46 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    if TYPE_CHECKING:  #42 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Pure], _coconut.typing.Type[Free]], ...]]'  #42 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FreeF]]'  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        _coconut_union_variants = ('Pure', 'Free')  #42 (line in Coconut source)

    if TYPE_CHECKING:  #51 (line in Coconut source)
        def __fmap__(self: FreeF, func: _coconut.typing.Callable[[T.Any], T.Any]) -> FreeF:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #51 (line in Coconut source)
                if _coconut.isinstance(self, Pure) or _coconut.isinstance(self, Free):  #51 (line in Coconut source)
                    pass  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #51 (line in Coconut source)
            if _coconut.isinstance(self, Pure):  #53 (line in Coconut source)
                x = self.x  #53 (line in Coconut source)
                return Pure(x)  #53 (line in Coconut source)
            if _coconut.isinstance(self, Free):  #54 (line in Coconut source)
                fx = self.fx  #54 (line in Coconut source)
                return Free(fmap(func, fx))  #54 (line in Coconut source)


            raise _coconut.NotImplementedError  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'FreeF'}, classdict=_coconut.locals())  #51 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #51 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #51 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
            if not _coconut_match_check_0:  #53 (line in Coconut source)
                if _coconut_match_args_len == 2:  #53 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Pure):  #53 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Pure and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Pure, 'Pure', 1)  #53 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #53 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    x = _coconut_match_set_name_x  #53 (line in Coconut source)

                    return Pure(x)  #53 (line in Coconut source)

            if not _coconut_match_check_0:  #54 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #54 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #54 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Free):  #54 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Free and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Free, 'Free', 1)  #54 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_3  #54 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #54 (line in Coconut source)
                            _coconut_match_set_name_fx = _coconut_match_temp_4[0]  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_0 = True  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    fx = _coconut_match_set_name_fx  #54 (line in Coconut source)
                    func = _coconut_match_set_name_func  #54 (line in Coconut source)

                    return Free(fmap(func, fx))  #54 (line in Coconut source)



            if _coconut_match_check_0 is False:  #51 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #42 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FreeF = _coconut.class_named(_coconut_py_str('FreeF'))(_coconut_union_FreeF)  #42 (line in Coconut source)
class Pure(_coconut_union_FreeF, _coconut.NamedTuple("Pure", [("x", 'T.Any')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('x',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        x: T.Any  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #47 (line in Coconut source)
class Free(_coconut_union_FreeF, _coconut.NamedTuple("Free", [("fx", 'T.Any')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('fx',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        fx: T.Any  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fx,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fx',))  #48 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    FreeF: _coconut.typing.TypeAlias = Pure | Free  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _coconut_union_FreeF.__union_variants__ = (Pure, Free)  #42 (line in Coconut source)
    _coconut_union_FreeF.__union__ = _coconut_union_FreeF  #42 (line in Coconut source)
    FreeF = _coconut_union_FreeF  #42 (line in Coconut source)

_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #68 (line in Coconut source)
if TYPE_CHECKING:  #57 (line in Coconut source)
    class _coconut_data_fields_FreeT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #57 (line in Coconut source)
        __match_args__ = ('action',)  #57 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'FreeT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def action(self) -> 'T.Any':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    class _coconut_data_fields_FreeT(_coconut.NamedTuple("FreeT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #57 (line in Coconut source)
        __slots__ = ()  #57 (line in Coconut source)
class FreeT(_coconut_data_fields_FreeT[_coconut_typevar_F_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #57 (line in Coconut source)
    """
    newtype FreeT f m a = FreeT {runFreeT :: m (FreeF f a (FreeT f m a))}
    """  #60 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('action',)  #57 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        action: T.Any  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #57 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #57 (line in Coconut source)
        __iter_getitem__ = None  #57 (line in Coconut source)

    @staticmethod  #61 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> FreeT[T.Any, T.Any, _coconut_typevar_B_0]:  #62 (line in Coconut source)
        return FreeT(pure(Pure(x)))  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __fmap__(self,  #64 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> FreeT[_coconut_typevar_F_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #65 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #64 (line in Coconut source)
            lambda a: FreeT(pure(Pure(func(a)))))  #65 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], FreeT[_coconut_typevar_F_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> FreeT[_coconut_typevar_F_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #68 (line in Coconut source)
        return FreeT(Bind(self, func))  #71 (line in Coconut source)


    @staticmethod  #73 (line in Coconut source)
    def __lift__(m: T.Any) -> FreeT:  #74 (line in Coconut source)
        return FreeT(fmap(Pure, m))  #74 (line in Coconut source)


    @staticmethod  #76 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def __liftIO__(io: T.Any) -> FreeT:  #77 (line in Coconut source)
        return _coconut_tail_call_of(FreeT.__lift__)(liftIO(io))  #77 (line in Coconut source)


    def __repr__(self) -> str:  #79 (line in Coconut source)
        return "<FreeT>"  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #79 (line in Coconut source)

_nullFreeT: FreeT = FreeT(pure(Pure(None)))  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def asFreeT(m: T.Any) -> FreeT:  #85 (line in Coconut source)
    """
    asFreeT :: FreeT f m a -> FreeT f m a
    -- resolves placeholders like pure(x) and lift(m) to FreeT
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullFreeT)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asFreeT)  #85 (line in Coconut source)


class _Conts(_coconut.collections.namedtuple("_Conts", ('conts',))):  #93 (line in Coconut source)
    """The rest of a program as one continuation (see Control.Monad.Free's)."""  #94 (line in Coconut source)


    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('conts',)  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conts,) = _coconut.data_field_getters(1)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)

if TYPE_CHECKING:  #97 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Tuple[T.Any, ...]', _coconut.globals())  #97 (line in Coconut source)



@_coconut_tco  #100 (line in Coconut source)
def _run(m: FreeT, conts: _Stack) -> T.Any:  #100 (line in Coconut source)
    while True:  #100 (line in Coconut source)
        _coconut_match_to_0 = m.action  #101 (line in Coconut source)
        _coconut_match_check_1 = False  #101 (line in Coconut source)
        if TYPE_CHECKING:  #101 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #101 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #101 (line in Coconut source)
            inner = _coconut_sentinel  #101 (line in Coconut source)
            cont = _coconut_sentinel  #101 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #101 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #101 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #101 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_5[0]  #101 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_5[1]  #101 (line in Coconut source)
                _coconut_match_check_1 = True  #101 (line in Coconut source)
        if _coconut_match_check_1:  #101 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #101 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #101 (line in Coconut source)
        if _coconut_match_check_1:  #101 (line in Coconut source)
            try:  #102 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #102 (line in Coconut source)
            except _coconut.NameError:  #102 (line in Coconut source)
                _coconut_tre_check_0 = False  #102 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #102 (line in Coconut source)
                (m, conts,) = (asFreeT(inner), (cont, conts),)  #102 (line in Coconut source)
                continue  #102 (line in Coconut source)
            else:  #102 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asFreeT(inner), (cont, conts))  #102 (line in Coconut source)

        elif TYPE_CHECKING:  #102 (line in Coconut source)
            assert not _coconut.isinstance(m.action, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #102 (line in Coconut source)
        if not conts:  #103 (line in Coconut source)
            return m.action  #104 (line in Coconut source)
        _coconut_match_to_1 = m.action  #105 (line in Coconut source)
        _coconut_match_check_2 = False  #105 (line in Coconut source)
        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #105 (line in Coconut source)
            x = _coconut_sentinel  #105 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, _PurePlaceholder if TYPE_CHECKING or _coconut_type(_PurePlaceholder) is _coconut_type else _coconut_checkable(_PurePlaceholder)):  #105 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_to_1, _PurePlaceholder, '_PurePlaceholder', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #105 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_temp_6[0]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Pure):  #105 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Pure and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, Pure, 'Pure', 1)  #105 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #105 (line in Coconut source)
                        _coconut_match_check_2 = True  #105 (line in Coconut source)
        if _coconut_match_check_2:  #105 (line in Coconut source)
            x = _coconut_match_set_name_x  #105 (line in Coconut source)
        if _coconut_match_check_2:  #105 (line in Coconut source)
            return _coconut_tail_call_of(_apply)(x, conts)  #106 (line in Coconut source)
        return _coconut_tail_call_of((bind))(m.action, _coconut_partial(_step, conts))  #107 (line in Coconut source)
        return None  #100 (line in Coconut source)


_coconut_recursive_func_0 = _run  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #100 (line in Coconut source)


if TYPE_CHECKING:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def _step(conts: _Stack, step: FreeF) -> T.Any:  #110 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #110 (line in Coconut source)
            if _coconut.isinstance(step, Pure) or _coconut.isinstance(step, Free):  #110 (line in Coconut source)
                pass  #110 (line in Coconut source)
            else:  #110 (line in Coconut source)
                _coconut.match_must_be_total(step)  #110 (line in Coconut source)
        if _coconut.isinstance(step, Pure):  #112 (line in Coconut source)
            x = step.x  #112 (line in Coconut source)
            return _apply(x, conts)  #112 (line in Coconut source)
        if _coconut.isinstance(step, Free):  #113 (line in Coconut source)
            fx = step.fx  #113 (line in Coconut source)
            return pure(Free(fmap(lambda sub: FreeT(Bind(sub, _Conts(conts))), fx)))  #113 (line in Coconut source)


        raise _coconut.NotImplementedError  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('2 conts, step', {"conts": '_Stack', "step": 'FreeF', "return": 'T.Any'})  #110 (line in Coconut source)
    def _step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        if not _coconut_match_check_3:  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conts" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Pure):  #112 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Pure and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Pure, 'Pure', 1)  #112 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_3 = True  #112 (line in Coconut source)
            if _coconut_match_check_3:  #112 (line in Coconut source)
                conts = _coconut_match_set_name_conts  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)

                return _coconut_tail_call_of(_apply)(x, conts)  #112 (line in Coconut source)

        if not _coconut_match_check_3:  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conts" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_match_args[0]  #113 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Free):  #113 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Free and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Free, 'Free', 1)  #113 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_12[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_3 = True  #113 (line in Coconut source)
            if _coconut_match_check_3:  #113 (line in Coconut source)
                conts = _coconut_match_set_name_conts  #113 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #113 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Free(fmap(lambda sub: FreeT(Bind(sub, _Conts(conts))), fx)))  #113 (line in Coconut source)



        if _coconut_match_check_3 is False:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _step', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)




if TYPE_CHECKING:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def _apply(x: T.Any, conts: _Stack) -> T.Any:  #116 (line in Coconut source)
        """Runs the continuations on the result x."""  #116 (line in Coconut source)

        _coconut_case_x_0 = x  #119 (line in Coconut source)
        if not conts:  #119 (line in Coconut source)
            return pure(Pure(_coconut_case_x_0))  #119 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((conts,)))  #120 (line in Coconut source)
        _coconut_case_item_0 = conts  #120 (line in Coconut source)
        if _coconut.bool():  #120 (line in Coconut source)
            _coconut_case_inner_0 = _coconut_case_rest_0 = _coconut_sentinel  #120 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #120 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #120 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Conts)  #120 (line in Coconut source)
            _coconut_case_x_1 = x  #120 (line in Coconut source)
            if not _coconut_case_inner_0:  #120 (line in Coconut source)
                return _apply(_coconut_case_x_1, _coconut_case_rest_0)  #120 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((conts,)))  #121 (line in Coconut source)
        if _coconut.isinstance(conts, _coconut.abc.Sequence) and not _coconut.isinstance(conts, (_coconut.str, _coconut.bytes)) and _coconut.len(conts) == 2 and _coconut.bool():  #121 (line in Coconut source)
            _coconut_case_inner_1 = _coconut_case_rest_1 = _coconut_sentinel  #121 (line in Coconut source)
            _coconut_case_item_2 = conts[0]  # pyright: ignore[reportGeneralTypeIssues]  #121 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _Conts)  #121 (line in Coconut source)
            return _apply(x, (_coconut_case_inner_1[0], (_Conts(_coconut_case_inner_1[1]), _coconut_case_rest_1)))  #121 (line in Coconut source)
        _coconut_case_conts_0 = _coconut_sentinel  #122 (line in Coconut source)
        return _run(asFreeT(_coconut_case_conts_0[0](x)), _coconut_case_conts_0[1])  #122 (line in Coconut source)


else:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    @_coconut_match_params('0 x, conts', {"x": 'T.Any', "conts": '_Stack', "return": 'T.Any'})  #116 (line in Coconut source)
    def _apply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """Runs the continuations on the result x."""  #116 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #116 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #116 (line in Coconut source)
        while True:  #116 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #116 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #116 (line in Coconut source)
            if not _coconut_match_check_4:  #119 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conts" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #119 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conts")  #119 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #119 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_14  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_4 = True  #119 (line in Coconut source)
                if _coconut_match_check_4:  #119 (line in Coconut source)
                    x = _coconut_match_set_name_x  #119 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #119 (line in Coconut source)
                    if not conts:  #119 (line in Coconut source)

                        return _coconut_tail_call_of(pure)(Pure(x))  #119 (line in Coconut source)
                    else:  #119 (line in Coconut source)
                        _coconut_match_check_4 = False  #119 (line in Coconut source)

            if not _coconut_match_check_4:  #120 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #120 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #120 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2):  #120 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[0]  #120 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_15[1]  #120 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, _Conts):  #120 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Conts and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, _Conts, '_Conts', 1)  #120 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #120 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_17[0]  #120 (line in Coconut source)
                                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                                    _coconut_match_check_4 = True  #120 (line in Coconut source)
                if _coconut_match_check_4:  #120 (line in Coconut source)
                    x = _coconut_match_set_name_x  #120 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #120 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #120 (line in Coconut source)
                    if not inner:  #120 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #120 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, (_Conts(inner), rest) if not inner)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)

                        try:  #120 (line in Coconut source)
                            _coconut_tre_check_0 = _apply is _coconut_recursive_func_1  #120 (line in Coconut source)
                        except _coconut.NameError:  #120 (line in Coconut source)
                            _coconut_tre_check_0 = False  #120 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #120 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, rest)  #120 (line in Coconut source)
                            continue  #120 (line in Coconut source)
                        else:  #120 (line in Coconut source)
                            return _coconut_tail_call_of(_apply)(x, rest)  #120 (line in Coconut source)

                    else:  #120 (line in Coconut source)
                        _coconut_match_check_4 = False  #120 (line in Coconut source)

            if not _coconut_match_check_4:  #121 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #121 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #121 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #121 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2):  #121 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_18[1]  #121 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_19, _Conts):  #121 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Conts and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, _Conts, '_Conts', 1)  #121 (line in Coconut source)
                            if _coconut_match_temp_20 is not None:  #121 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_20[0]  #121 (line in Coconut source)
                                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                    _coconut_match_check_4 = True  #121 (line in Coconut source)
                if _coconut_match_check_4:  #121 (line in Coconut source)
                    x = _coconut_match_set_name_x  #121 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #121 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #121 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #121 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, (_Conts(inner), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)

                    try:  #121 (line in Coconut source)
                        _coconut_tre_check_0 = _apply is _coconut_recursive_func_1  #121 (line in Coconut source)
                    except _coconut.NameError:  #121 (line in Coconut source)
                        _coconut_tre_check_0 = False  #121 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #121 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, (inner[0], (_Conts(inner[1]), rest)))  #121 (line in Coconut source)
                        continue  #121 (line in Coconut source)
                    else:  #121 (line in Coconut source)
                        return _coconut_tail_call_of(_apply)(x, (inner[0], (_Conts(inner[1]), rest)))  #121 (line in Coconut source)


            if not _coconut_match_check_4:  #122 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("conts" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #122 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("conts")  #122 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21  #122 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_22  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_4 = True  #122 (line in Coconut source)
                if _coconut_match_check_4:  #122 (line in Coconut source)
                    x = _coconut_match_set_name_x  #122 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #122 (line in Coconut source)

                    return _coconut_tail_call_of(_run)(asFreeT(conts[0](x)), conts[1])  #122 (line in Coconut source)



            if _coconut_match_check_4 is False:  #116 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _apply', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)
            return None  #116 (line in Coconut source)

    _coconut_recursive_func_1 = _apply  #116 (line in Coconut source)



@_coconut_tco  #125 (line in Coconut source)
def runFreeT(m: T.Any) -> T.Any:  #125 (line in Coconut source)
    """
    runFreeT :: FreeT f m a -> m (FreeF f a (FreeT f m a))
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asFreeT(m), ())  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFreeT)  #125 (line in Coconut source)


def wrap(fx: T.Any) -> FreeT:  #132 (line in Coconut source)
    """
    wrap :: MonadFree f m => f (m a) -> m a
    -- the program that runs fx, whose fields hold the rest of it (this
    --  one makes a FreeT, and Control.Monad.Free's a FreeMonad)
    """  #137 (line in Coconut source)
    return FreeT(pure(Free(fx)))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrap)  #132 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def liftF(fx: T.Any) -> FreeT:  #141 (line in Coconut source)
    """
    liftF :: (Functor f, MonadFree f m) => f a -> m a
    -- the program of the one instruction fx
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(wrap)(fmap(FreeT.__pure__, fx))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftF)  #141 (line in Coconut source)


def _later(func: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any], FreeT]):  #149 (line in Coconut source)
    """func, giving a program that only calls it once it runs (so that a long program isn't rewritten all at once)."""  #150 (line in Coconut source)
    return lambda x: FreeT.__pure__(x).__bind__(func)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_later)  #149 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _fold_step(on_pure: _coconut.typing.Callable[[T.Any], T.Any], on_free: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #154 (line in Coconut source)
    """runFreeT(m) >>= on_pure for a result, or on_free for an instruction."""  #155 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runFreeT(m),  #156 (line in Coconut source)
        (lambda step: on_pure(step.x) if (_coconut.isinstance)(step, Pure) else on_free(step.fx)))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_step)  #154 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def iterT(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #161 (line in Coconut source)
    """
    iterT :: (Functor f, Monad m) => (f (m a) -> m a) -> FreeT f m a -> m a
    -- interprets the program in m with an algebra whose instruction
    --  fields hold the actions for the rest of the program
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(_fold_step)(pure, _coconut_base_compose(_coconut_partial(fmap, _coconut_partial(_suspended, _coconut_partial(iterT, alg))), (alg, 0, False)), m)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterT)  #161 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _suspended(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #170 (line in Coconut source)
    """func(x), as an action that only calls func once it runs in some monad."""  #171 (line in Coconut source)
    return _coconut_tail_call_of(DeferredBind)(pure(x), func)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_suspended)  #170 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _over(  #175 (line in Coconut source)
    step_action: T.Any,  #176 (line in Coconut source)
    on_pure: _coconut.typing.Callable[[T.Any], T.Any],  #177 (line in Coconut source)
    on_free: _coconut.typing.Callable[[T.Any], T.Any]  #178 (line in Coconut source)
    ) -> T.Any:  #179 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lift(step_action),  #180 (line in Coconut source)
        (lambda step: on_pure(step.x) if (_coconut.isinstance)(step, Pure) else on_free(step.fx)))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over)  #175 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def iterTM(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #185 (line in Coconut source)
    """
    iterTM :: (Functor f, Monad m, MonadTrans t, Monad (t m)) => (f (t m a) -> t m a) -> FreeT f m a -> t m a
    -- iterT, but into another transformer of m
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(_over)(runFreeT(m), pure, _coconut_base_compose(_coconut_partial(fmap, _coconut_partial(_suspended, _coconut_partial(iterTM, alg))), (alg, 0, False)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterTM)  #185 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def foldFreeT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #193 (line in Coconut source)
    """
    foldFreeT :: (MonadTrans t, Monad (t m), Monad m) => (forall n x. Monad n => f x -> t n x) -> FreeT f m a -> t m a
    -- interprets each instruction in another transformer of m with nat
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(_over)(runFreeT(m), pure, lambda fx: (bind)(nat(fx), _coconut_partial(foldFreeT, nat)))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldFreeT)  #193 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def retractT(m: T.Any) -> T.Any:  #201 (line in Coconut source)
    """
    retractT :: (MonadTrans t, Monad (t m), Monad m) => FreeT (t m) m a -> t m a
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(foldFreeT)(ident, m)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retractT)  #201 (line in Coconut source)


def hoistFreeT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> FreeT:  #208 (line in Coconut source)
    """
    hoistFreeT :: (Functor m, Functor f) => (forall a. m a -> n a) -> FreeT f m b -> FreeT f n b
    -- changes the monad that the program runs in
    """  #212 (line in Coconut source)
    return FreeT(nat((fmap)(_coconut_partial(fmap, _later(_coconut_partial(hoistFreeT, nat))), runFreeT(m))))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistFreeT)  #208 (line in Coconut source)


def transFreeT(nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> FreeT:  #216 (line in Coconut source)
    """
    transFreeT :: (Monad m, Functor g) => (forall a. f a -> g a) -> FreeT f m b -> FreeT g m b
    -- translates every instruction with nat
    """  #220 (line in Coconut source)
    return FreeT(  #221 (line in Coconut source)
        _fold_step(  #222 (line in Coconut source)
            _coconut_base_compose(Pure, (pure, 0, False)), lambda fx: pure(Free(fmap(_later(_coconut_partial(transFreeT, nat)), nat(fx)))), m))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transFreeT)  #216 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def joinFreeT(m: T.Any) -> T.Any:  #228 (line in Coconut source)
    """
    joinFreeT :: (Monad m, Traversable f) => FreeT f m a -> m (Free f a)
    -- runs all of m's effects first, leaving a plain free monad
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(_fold_step)(_coconut_base_compose(_F.Pure, (pure, 0, False)), lambda fx: fmap(_F.Free, traverse(joinFreeT, fx)), m)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinFreeT)  #228 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def toFreeT(m: T.Any) -> FreeT:  #236 (line in Coconut source)
    """
    toFreeT :: (Functor f, Monad m) => Free f a -> FreeT f m a
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of((either))(_coconut_forward_compose(_coconut_partial(fmap, _later(toFreeT)), wrap), FreeT.__pure__, _F.resume(m))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFreeT)  #236 (line in Coconut source)


def cutoff(n: int, m: T.Any) -> FreeT:  #243 (line in Coconut source)
    """
    cutoff :: (Functor f, Monad m) => Integer -> FreeT f m a -> FreeT f m (Maybe a)
    -- m's result, or Nothing if it needs more than n instructions
    """  #247 (line in Coconut source)
    return FreeT(  #248 (line in Coconut source)
        pure(Pure(nothing)) if n <= 0  #249 (line in Coconut source)
        else _fold_step(  #250 (line in Coconut source)
            _coconut_base_compose(Just, (Pure, 0, False), (pure, 0, False)), lambda fx: pure(Free(fmap(_later(_coconut_partial(cutoff, n - 1)), fx))), m))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutoff)  #243 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def partialIterT(n: int, nat: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> FreeT:  #256 (line in Coconut source)
    """
    partialIterT :: Monad m => Integer -> (forall a. f a -> m a) -> FreeT f m b -> FreeT f m b
    -- interprets the first n instructions with nat, and leaves the rest
    """  #260 (line in Coconut source)
    if n <= 0:  #261 (line in Coconut source)
        return _coconut_tail_call_of(asFreeT)(m)  #261 (line in Coconut source)
    return FreeT(  #261 (line in Coconut source)
        _fold_step(  #262 (line in Coconut source)
            _coconut_base_compose(Pure, (pure, 0, False)), lambda fx: _coconut_base_compose((bind)(nat(fx), _coconut_partial(partialIterT, n - 1, nat)), (runFreeT, 0, False)), m))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partialIterT)  #256 (line in Coconut source)


def intersperseT(fx: T.Any, m: T.Any) -> FreeT:  #268 (line in Coconut source)
    """
    intersperseT :: (Monad m, Functor f) => f a -> FreeT f m b -> FreeT f m b
    -- runs the instruction fx between every two instructions of m
    """  #272 (line in Coconut source)
    return FreeT(_fold_step(  #273 (line in Coconut source)
        _coconut_base_compose(Pure, (pure, 0, False)),  #274 (line in Coconut source)
        lambda step: pure(Free(fmap(_later(_coconut_partial(iterTM, _coconut_partial(_with_instruction, fx))), step))),  #275 (line in Coconut source)
        m))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperseT)  #268 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def _with_instruction(fx: T.Any, rest: T.Any) -> FreeT:  #280 (line in Coconut source)
    """The program wrap(rest), after the instruction fx."""  #281 (line in Coconut source)
    return _coconut_tail_call_of(wrap)(fmapConst(wrap(rest), fx))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_instruction)  #280 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def intercalateT(sep: T.Any, m: T.Any) -> T.Any:  #285 (line in Coconut source)
    """
    intercalateT :: (Monad m, MonadTrans t, Monad (t m)) => t m a -> FreeT (t m) m b -> t m b
    -- runs m's instructions as actions, with sep between every two
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(_over)(  #290 (line in Coconut source)
        runFreeT(m),  #291 (line in Coconut source)
        pure,  #292 (line in Coconut source)
        lambda fx: (bind)(fx, _coconut_lambda_partial(iterTM,  #293 (line in Coconut source)
            lambda rest: (bind)(sep, (lambda _: join(rest))))))  #294 (line in Coconut source)


# For FreeT over Identity (Haskell's Free f, from this module):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalateT)  #285 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def runFree(m: T.Any) -> FreeF:  #302 (line in Coconut source)
    """
    runFree :: Free f a -> FreeF f a (Free f a)
    -- the next step of a program that hasn't got any actions of another monad
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)((asTypeOf)(runFreeT(m), Identity(None)))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFree)  #302 (line in Coconut source)


def free(step: FreeF) -> FreeT:  #310 (line in Coconut source)
    """
    free :: FreeF f a (Free f a) -> Free f a
    """  #313 (line in Coconut source)
    return FreeT(Identity(step))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(free)  #310 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def retract(m: T.Any) -> T.Any:  #317 (line in Coconut source)
    """
    retract :: Monad f => Free f a -> f a
    -- runs a program whose instructions are themselves actions of a monad
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(_retract_step)(runFree(m))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retract)  #317 (line in Coconut source)


if TYPE_CHECKING:  #325 (line in Coconut source)
    @_coconut_tco  #325 (line in Coconut source)
    def _retract_step(step: FreeF) -> T.Any:  #325 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #325 (line in Coconut source)
            if _coconut.isinstance(step, Pure) or _coconut.isinstance(step, Free):  #325 (line in Coconut source)
                pass  #325 (line in Coconut source)
            else:  #325 (line in Coconut source)
                _coconut.match_must_be_total(step)  #325 (line in Coconut source)
        if _coconut.isinstance(step, Pure):  #327 (line in Coconut source)
            x = step.x  #327 (line in Coconut source)
            return pure(x)  #327 (line in Coconut source)
        if _coconut.isinstance(step, Free):  #328 (line in Coconut source)
            fx = step.fx  #328 (line in Coconut source)
            return (bind)(fx, retract)  #328 (line in Coconut source)


        raise _coconut.NotImplementedError  #325 (line in Coconut source)
else:  #325 (line in Coconut source)
    @_coconut_tco  #325 (line in Coconut source)
    @_coconut_match_params('1 step', {"step": 'FreeF', "return": 'T.Any'})  #325 (line in Coconut source)
    def _retract_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #325 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #325 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #325 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #325 (line in Coconut source)
        if not _coconut_match_check_5:  #327 (line in Coconut source)
            if _coconut_match_args_len == 1:  #327 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #327 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Pure):  #327 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Pure and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, Pure, 'Pure', 1)  #327 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #327 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[0]  #327 (line in Coconut source)
                        if not _coconut_match_kwargs:  #327 (line in Coconut source)
                            _coconut_match_check_5 = True  #327 (line in Coconut source)
            if _coconut_match_check_5:  #327 (line in Coconut source)
                x = _coconut_match_set_name_x  #327 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #327 (line in Coconut source)

        if not _coconut_match_check_5:  #328 (line in Coconut source)
            if _coconut_match_args_len == 1:  #328 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #328 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Free):  #328 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Free and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, Free, 'Free', 1)  #328 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #328 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_26[0]  #328 (line in Coconut source)
                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                            _coconut_match_check_5 = True  #328 (line in Coconut source)
            if _coconut_match_check_5:  #328 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #328 (line in Coconut source)

                return _coconut_tail_call_of((bind))(fx, retract)  #328 (line in Coconut source)



        if _coconut_match_check_5 is False:  #325 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _retract_step', _coconut_match_args, _coconut_match_kwargs)  #325 (line in Coconut source)




@_coconut_tco  #331 (line in Coconut source)
def iter(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #331 (line in Coconut source)
    """
    iter :: Functor f => (f a -> a) -> Free f a -> a
    -- folds the program with an algebra whose instruction fields hold the
    --  results of the rest of the program
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(_iter_step)(alg, runFree(m))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iter)  #331 (line in Coconut source)


if TYPE_CHECKING:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    def _iter_step(alg: _coconut.typing.Callable[[T.Any], T.Any], step: FreeF) -> T.Any:  #340 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #340 (line in Coconut source)
            if _coconut.isinstance(step, Pure) or _coconut.isinstance(step, Free):  #340 (line in Coconut source)
                pass  #340 (line in Coconut source)
            else:  #340 (line in Coconut source)
                _coconut.match_must_be_total(step)  #340 (line in Coconut source)
        if _coconut.isinstance(step, Pure):  #342 (line in Coconut source)
            x = step.x  #342 (line in Coconut source)
            return x  #342 (line in Coconut source)
        if _coconut.isinstance(step, Free):  #343 (line in Coconut source)
            fx = step.fx  #343 (line in Coconut source)
            return alg(fmap(_coconut_partial(iter, alg), fx))  #343 (line in Coconut source)


        raise _coconut.NotImplementedError  #340 (line in Coconut source)
else:  #340 (line in Coconut source)
    @_coconut_tco  #340 (line in Coconut source)
    @_coconut_match_params('2 alg, step', {"alg": '_coconut.typing.Callable[[T.Any], T.Any]', "step": 'FreeF', "return": 'T.Any'})  #340 (line in Coconut source)
    def _iter_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #340 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #340 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #340 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #340 (line in Coconut source)
        if not _coconut_match_check_6:  #342 (line in Coconut source)
            if _coconut_match_args_len == 2:  #342 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #342 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Pure):  #342 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Pure and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, Pure, 'Pure', 1)  #342 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #342 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28[0]  #342 (line in Coconut source)
                        if not _coconut_match_kwargs:  #342 (line in Coconut source)
                            _coconut_match_check_6 = True  #342 (line in Coconut source)
            if _coconut_match_check_6:  #342 (line in Coconut source)
                x = _coconut_match_set_name_x  #342 (line in Coconut source)

                return x  #342 (line in Coconut source)

        if not _coconut_match_check_6:  #343 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("alg" not in _coconut_match_kwargs):  #343 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_match_args[0]  #343 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #343 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Free):  #343 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Free and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, Free, 'Free', 1)  #343 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #343 (line in Coconut source)
                        _coconut_match_set_name_fx = _coconut_match_temp_30[0]  #343 (line in Coconut source)
                        if not _coconut_match_kwargs:  #343 (line in Coconut source)
                            _coconut_match_check_6 = True  #343 (line in Coconut source)
            if _coconut_match_check_6:  #343 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #343 (line in Coconut source)
                fx = _coconut_match_set_name_fx  #343 (line in Coconut source)

                return _coconut_tail_call_of(alg)(fmap(_coconut_partial(iter, alg), fx))  #343 (line in Coconut source)



        if _coconut_match_check_6 is False:  #340 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _iter_step', _coconut_match_args, _coconut_match_kwargs)  #340 (line in Coconut source)




@_coconut_tco  #346 (line in Coconut source)
def iterM(alg: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #346 (line in Coconut source)
    """
    iterM :: (Functor f, Monad m) => (f (m a) -> m a) -> Free f a -> m a
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(iterT)(alg, hoistFreeT(_coconut_base_compose(runIdentity, (pure, 0, False)), m))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterM)  #346 (line in Coconut source)


__all__ = [  #353 (line in Coconut source)
    "FreeF",  #354 (line in Coconut source)
    "Pure",  #355 (line in Coconut source)
    "Free",  #356 (line in Coconut source)
    "FreeT",  #357 (line in Coconut source)
    "asFreeT",  #358 (line in Coconut source)
    "runFreeT",  #359 (line in Coconut source)
    "wrap",  #360 (line in Coconut source)
    "liftF",  #361 (line in Coconut source)
    "iterT",  #362 (line in Coconut source)
    "iterTM",  #363 (line in Coconut source)
    "foldFreeT",  #364 (line in Coconut source)
    "retractT",  #365 (line in Coconut source)
    "hoistFreeT",  #366 (line in Coconut source)
    "transFreeT",  #367 (line in Coconut source)
    "joinFreeT",  #368 (line in Coconut source)
    "toFreeT",  #369 (line in Coconut source)
    "cutoff",  #370 (line in Coconut source)
    "partialIterT",  #371 (line in Coconut source)
    "intersperseT",  #372 (line in Coconut source)
    "intercalateT",  #373 (line in Coconut source)
    "runFree",  #374 (line in Coconut source)
    "free",  #375 (line in Coconut source)
    "retract",  #376 (line in Coconut source)
    "iter",  #377 (line in Coconut source)
    "iterM"]  #378 (line in Coconut source)
