#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe8b2a561

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Data/Machine/Plan.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Machine.Plan: writing a machine as a program.

    @do
    async def pairs() -> Plan[Is[int], (int; int), Unit]:
        x = await await_
        y = await await_
        return yield_((x, y))

    run(source(range(4)) ~> repeatedly(pairs())) == [(0, 1), (2, 3)]

A plan stops the machine if there isn't any input for an await_, unless it's in
an alt, whose other side goes on then. Data.Machine.Type's construct,
repeatedly, and unfoldPlan make machines from plans.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.base.classes import Pure as _PurePlaceholder  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import liftIO  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.base.types import maybe  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Data.Machine.Is import Refl  #21 (line in Coconut source)
from prelude.Data.Machine.Type import Acting  #22 (line in Coconut source)
from prelude.Data.Machine.Type import Await  #22 (line in Coconut source)
from prelude.Data.Machine.Type import Later  #22 (line in Coconut source)
from prelude.Data.Machine.Type import MachineT  #22 (line in Coconut source)
from prelude.Data.Machine.Type import Stop  #22 (line in Coconut source)
from prelude.Data.Machine.Type import Yield  #22 (line in Coconut source)
from prelude.Data.Machine.Type import force  #22 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #60 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_PlanT: 'PlanT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]'  #25 (line in Coconut source)
class _coconut_union_PlanT(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #25 (line in Coconut source)
    """
    newtype PlanT k o m a
    -- a program that awaits what it asks for with requests of type K, yields
    --  Os, and results in an A: a MonadPlus, MonadTrans, MonadIO, and MonadFail
    --  (which stops)
    """  #31 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_PlanT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PlanT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('_Done', '_Fail', '_Yield', '_Await', '_Lift', '_Bind', '_Alt')  #25 (line in Coconut source)

    @staticmethod  #41 (line in Coconut source)
    def __pure__(x: T.Any) -> PlanT[T.Any, T.Any, T.Any]:  #42 (line in Coconut source)
        return _Done(x)  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def __lift__(m: T.Any) -> PlanT[T.Any, T.Any, T.Any]:  #45 (line in Coconut source)
        return _Lift(m)  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    def __liftIO__(io: T.Any) -> PlanT[T.Any, T.Any, T.Any]:  #48 (line in Coconut source)
        return _Lift(liftIO(io))  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    def __fail__(_: str) -> PlanT[T.Any, T.Any, T.Any]:  #51 (line in Coconut source)
        return _Fail()  #51 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    def __empty__() -> PlanT[T.Any, T.Any, T.Any]:  #54 (line in Coconut source)
        return _Fail()  #54 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Done[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Fail[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Yield[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Await[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Alt[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
        return _Bind(self, _coconut_base_compose(func, (_Done, 0, False)))  #56 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Done[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Fail[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Yield[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Await[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Alt[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_B_1]]) -> PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)
        return _Bind(self, func)  #58 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Done[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Fail[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Yield[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Await[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Alt[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]], other: PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_B_2]) -> PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)
        return _Alt(self, other)  #60 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Done[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Fail[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Yield[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Await[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Alt[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
        return "<PlanT>"  #62 (line in Coconut source)


#: type Plan k o a = forall m. PlanT k o m a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PlanT'))(_coconut_union_PlanT)  #25 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_fields__Done(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #32 (line in Coconut source)
        __match_args__ = ('x',)  #32 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Done[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def x(self) -> 'T.Any':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields__Done(_coconut.typing.NamedTuple("_Done", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class _Done(_coconut_union_PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut_data_fields__Done[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('x',)  #32 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        x: T.Any  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #32 (line in Coconut source)
class _Fail(_coconut_union_PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut.collections.namedtuple("_Fail", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields__Yield(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #34 (line in Coconut source)
        __match_args__ = ('x',)  #34 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Yield[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def x(self) -> 'T.Any':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields__Yield(_coconut.typing.NamedTuple("_Yield", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class _Yield(_coconut_union_PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut_data_fields__Yield[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('x',)  #34 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        x: T.Any  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #34 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_fields__Await(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #35 (line in Coconut source)
        __match_args__ = ('request',)  #35 (line in Coconut source)
        def __new__(cls, request: 'T.Any') -> '_Await[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def request(self) -> 'T.Any':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    class _coconut_data_fields__Await(_coconut.typing.NamedTuple("_Await", [("request", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #35 (line in Coconut source)
        __slots__ = ()  #35 (line in Coconut source)
class _Await(_coconut_union_PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut_data_fields__Await[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('request',)  #35 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        request: T.Any  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (request,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('request',))  #35 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields__Lift(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('action',)  #36 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> '_Lift[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def action(self) -> 'T.Any':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields__Lift(_coconut.typing.NamedTuple("_Lift", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class _Lift(_coconut_union_PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut_data_fields__Lift[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('action',)  #36 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        action: T.Any  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #36 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.Tuple['T.Any', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #37 (line in Coconut source)
        __match_args__ = ('plan', 'func')  #37 (line in Coconut source)
        def __new__(cls, plan: 'T.Any', func: '_coconut.typing.Callable[[T.Any], T.Any]') -> '_Bind[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def plan(self) -> 'T.Any':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields__Bind(_coconut.typing.NamedTuple("_Bind", [("plan", 'T.Any'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class _Bind(_coconut_union_PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut_data_fields__Bind[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('plan', 'func')  #37 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        plan: T.Any  #37 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (plan, func,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('plan', 'func'))  #37 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #38 (line in Coconut source)
        __match_args__ = ('plan', 'other')  #38 (line in Coconut source)
        def __new__(cls, plan: 'T.Any', other: 'T.Any') -> '_Alt[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def plan(self) -> 'T.Any':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def other(self) -> 'T.Any':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.NamedTuple("_Alt", [("plan", 'T.Any'), ("other", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]):  #38 (line in Coconut source)
        __slots__ = ()  #38 (line in Coconut source)
class _Alt(_coconut_union_PlanT[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('plan', 'other')  #38 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #38 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #38 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        plan: T.Any  #38 (line in Coconut source)
        other: T.Any  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (plan, other,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('plan', 'other'))  #38 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    PlanT = _coconut.typing.Union[_Done[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Fail[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Yield[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Await[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Lift[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Bind[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0], _Alt[_coconut_typevar_K_0, _coconut_typevar_O_0, _coconut_typevar_A_0]]  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_PlanT.__union_variants__ = (_Done, _Fail, _Yield, _Await, _Lift, _Bind, _Alt)  #25 (line in Coconut source)
    _coconut_union_PlanT.__union__ = _coconut_union_PlanT  #25 (line in Coconut source)
    PlanT = _coconut_union_PlanT  #25 (line in Coconut source)

_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    Plan = _coconut.TypeAliasType("Plan", 'PlanT[_coconut_typevar_K_1, _coconut_typevar_O_1, _coconut_typevar_A_1]', type_params=(_coconut_typevar_K_1, _coconut_typevar_O_1, _coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    Plan = _coconut_type_alias('Plan', 'PlanT[_coconut_typevar_K_1, _coconut_typevar_O_1, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_K_1, _coconut_typevar_O_1, _coconut_typevar_A_1,))  #66 (line in Coconut source)

if TYPE_CHECKING:  #67 (line in Coconut source)
    _P = _coconut.TypeAliasType("_P", 'PlanT[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    _P = _coconut_type_alias('_P', 'PlanT[T.Any, T.Any, T.Any]', _coconut.globals())  #67 (line in Coconut source)

if TYPE_CHECKING:  #68 (line in Coconut source)
    _M = _coconut.TypeAliasType("_M", 'MachineT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    _M = _coconut_type_alias('_M', 'MachineT[T.Any, T.Any]', _coconut.globals())  #68 (line in Coconut source)



# What's left of a plan is a linked list of frames, innermost first, and what
#  machine to go on with at the end of it.


class _coconut_union__Frame(_coconut.union_base):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    if TYPE_CHECKING:  #75 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Then], _coconut.typing.Type[_Else]], ...]]'  #75 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #75 (line in Coconut source)
    else:  #75 (line in Coconut source)
        _coconut_union_variants = ('_Then', '_Else')  #75 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #75 (line in Coconut source)
class _Then(_coconut_union__Frame, _coconut.typing.NamedTuple("_Then", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('func',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #76 (line in Coconut source)
class _Else(_coconut_union__Frame, _coconut.typing.NamedTuple("_Else", [("plan", 'T.Any')]), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('plan',)  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        plan: T.Any  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (plan,) = _coconut.data_field_getters(1)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('plan',))  #77 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    _Frame = _Then | _Else  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_Then, _Else)  #75 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #75 (line in Coconut source)
    _Frame = _coconut_union__Frame  #75 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def machineOf(plan: T.Any, frames: T.Any, end: _coconut.typing.Callable[[T.Any], _M]) -> _M:  #80 (line in Coconut source)
    """The machine that does what a plan says, and then goes on with end(its result)."""  #81 (line in Coconut source)
    while True:  #80 (line in Coconut source)
        _coconut_case_match_to_0 = (asTypeOf)(plan, _done)  #81 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #83 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #83 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #83 (line in Coconut source)
            inner = _coconut_sentinel  #83 (line in Coconut source)
            func = _coconut_sentinel  #83 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Bind):  #83 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Bind, '_Bind', 2)  #83 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #83 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #83 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0[1]  #83 (line in Coconut source)
                _coconut_case_match_check_0 = True  #83 (line in Coconut source)
        if _coconut_case_match_check_0:  #83 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #83 (line in Coconut source)
            func = _coconut_match_set_name_func  #83 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #83 (line in Coconut source)
            try:  #84 (line in Coconut source)
                _coconut_tre_check_0 = machineOf is _coconut_recursive_func_0  #84 (line in Coconut source)
            except _coconut.NameError:  #84 (line in Coconut source)
                _coconut_tre_check_0 = False  #84 (line in Coconut source)
            if _coconut_tre_check_0:  #84 (line in Coconut source)
                (plan, frames, end,) = (inner, (_Then(func), frames), end,)  #84 (line in Coconut source)
                continue  #84 (line in Coconut source)
            else:  #84 (line in Coconut source)
                return _coconut_tail_call_of(machineOf)(inner, (_Then(func), frames), end)  #84 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #85 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #85 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_sentinel  #85 (line in Coconut source)
                inner = _coconut_sentinel  #85 (line in Coconut source)
                other = _coconut_sentinel  #85 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Alt):  #85 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Alt, '_Alt', 2)  #85 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #85 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_1[0]  #85 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_1[1]  #85 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_case_match_check_0:  #85 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #85 (line in Coconut source)
                other = _coconut_match_set_name_other  #85 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #85 (line in Coconut source)
                try:  #86 (line in Coconut source)
                    _coconut_tre_check_0 = machineOf is _coconut_recursive_func_0  #86 (line in Coconut source)
                except _coconut.NameError:  #86 (line in Coconut source)
                    _coconut_tre_check_0 = False  #86 (line in Coconut source)
                if _coconut_tre_check_0:  #86 (line in Coconut source)
                    (plan, frames, end,) = (inner, (_Else(other), frames), end,)  #86 (line in Coconut source)
                    continue  #86 (line in Coconut source)
                else:  #86 (line in Coconut source)
                    return _coconut_tail_call_of(machineOf)(inner, (_Else(other), frames), end)  #86 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #87 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #87 (line in Coconut source)
                x = _coconut_sentinel  #87 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Yield):  #87 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Yield, '_Yield', 1)  #87 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2[0]  #87 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_case_match_check_0:  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #87 (line in Coconut source)
                return _coconut_tail_call_of(Yield)(x, Later(lambda: _return((), frames, end)))  #88 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #89 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_sentinel  #89 (line in Coconut source)
                request = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Await):  #89 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Await, '_Await', 1)  #89 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #89 (line in Coconut source)
                    _coconut_match_set_name_request = _coconut_match_temp_3[0]  #89 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_case_match_check_0:  #89 (line in Coconut source)
                request = _coconut_match_set_name_request  #89 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #89 (line in Coconut source)
                return _coconut_tail_call_of(Await)(lambda x: _return(x, frames, end), request, Later(lambda: _give_up(frames, end)))  #90 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #91 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #91 (line in Coconut source)
                x = _coconut_sentinel  #91 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lift):  #91 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lift, '_Lift', 1)  #91 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #91 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4[0]  #91 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, _PurePlaceholder):  #91 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, _PurePlaceholder, '_PurePlaceholder', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #91 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #91 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_case_match_check_0:  #91 (line in Coconut source)
                x = _coconut_match_set_name_x  #91 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #91 (line in Coconut source)
                return _coconut_tail_call_of(_return)(x, frames, end)  #92 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #93 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #93 (line in Coconut source)
                action = _coconut_sentinel  #93 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lift):  #93 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lift, '_Lift', 1)  #93 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #93 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_7[0]  #93 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_case_match_check_0:  #93 (line in Coconut source)
                action = _coconut_match_set_name_action  #93 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #93 (line in Coconut source)
                return _coconut_tail_call_of(Acting)(fmap(lambda x: _return(x, frames, end), action))  #94 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #95 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #95 (line in Coconut source)
                x = _coconut_sentinel  #95 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Done):  #95 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Done, '_Done', 1)  #95 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #95 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8[0]  #95 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_case_match_check_0:  #95 (line in Coconut source)
                x = _coconut_match_set_name_x  #95 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #95 (line in Coconut source)
                return _coconut_tail_call_of(_return)(x, frames, end)  #96 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #97 (line in Coconut source)
            return _coconut_tail_call_of(_give_up)(frames, end)  #98 (line in Coconut source)
        return None  #80 (line in Coconut source)

_coconut_recursive_func_0 = machineOf  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(machineOf)  #80 (line in Coconut source)


_done: _P = _Done(())  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def _return(x: T.Any, frames: T.Any, end: _coconut.typing.Callable[[T.Any], _M]) -> _M:  #104 (line in Coconut source)
        """Goes on with a result."""  #104 (line in Coconut source)

        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 0:  #107 (line in Coconut source)
            return end(x)  #107 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 2 and _coconut.bool():  #108 (line in Coconut source)
            _coconut_case_item_0 = frames[0]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Then)  #108 (line in Coconut source)
            func = _coconut_case_item_0.func  #108 (line in Coconut source)
            _coconut_case_rest_0 = frames[1]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            return machineOf(func(x), _coconut_case_rest_0, end)  #108 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 2:  #109 (line in Coconut source)
            _coconut_case_rest_1 = frames[1]  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
            return _return(x, _coconut_case_rest_1, end)  #109 (line in Coconut source)


        raise _coconut.NotImplementedError  #104 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(x: T.Any, frames: T.Any, end: _coconut.typing.Callable[[T.Any], _M]) -> None:  #104 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.tuple) and _coconut.len(frames) == 0 or _coconut.isinstance(frames, _coconut.tuple) and _coconut.len(frames) == 2:  #104 (line in Coconut source)
            pass  #104 (line in Coconut source)
        else:  #104 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(frames, frames if not _coconut.isinstance(frames, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #104 (line in Coconut source)

else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('2 x, frames, end', {"x": 'T.Any', "frames": 'T.Any', "end": '_coconut.typing.Callable[[T.Any], _M]', "return": '_M'})  #105 (line in Coconut source)
    def _return(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """Goes on with a result."""  #104 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #104 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #104 (line in Coconut source)
        while True:  #104 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
            if not _coconut_match_check_0:  #107 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #107 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #107 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #107 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 0):  #107 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_10  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
                if _coconut_match_check_0:  #107 (line in Coconut source)
                    x = _coconut_match_set_name_x  #107 (line in Coconut source)
                    end = _coconut_match_set_name_end  #107 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #107 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _return:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)

                    return _coconut_tail_call_of(end)(x)  #107 (line in Coconut source)

            if not _coconut_match_check_0:  #108 (line in Coconut source)
                if not TYPE_CHECKING:  #108 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #108 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #108 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #108 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1]  #108 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #108 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #108 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_11[0]  #108 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_11[1]  #108 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_12  #108 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_13, _Then):  #108 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is _Then and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, _Then, '_Then', 1)  #108 (line in Coconut source)
                                if _coconut_match_temp_14 is not None:  #108 (line in Coconut source)
                                    _coconut_match_set_name_func = _coconut_match_temp_14[0]  #108 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                        _coconut_match_check_0 = True  #108 (line in Coconut source)
                    if _coconut_match_check_0:  #108 (line in Coconut source)
                        x = _coconut_match_set_name_x  #108 (line in Coconut source)
                        func = _coconut_match_set_name_func  #108 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #108 (line in Coconut source)
                        end = _coconut_match_set_name_end  #108 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #108 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _return:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)

                        return _coconut_tail_call_of(machineOf)(func(x), rest, end)  #108 (line in Coconut source)

            if not _coconut_match_check_0:  #109 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #109 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #109 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[1]  #109 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #109 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #109 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_15[1]  #109 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_16  #109 (line in Coconut source)
                            if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                _coconut_match_check_0 = True  #109 (line in Coconut source)
                    if _coconut_match_check_0:  #109 (line in Coconut source)
                        x = _coconut_match_set_name_x  #109 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #109 (line in Coconut source)
                        end = _coconut_match_set_name_end  #109 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #109 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _return:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)

                        try:  #109 (line in Coconut source)
                            _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #109 (line in Coconut source)
                        except _coconut.NameError:  #109 (line in Coconut source)
                            _coconut_tre_check_0 = False  #109 (line in Coconut source)
                        if _coconut_tre_check_0:  #109 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x, rest, end)  #109 (line in Coconut source)
                            continue  #109 (line in Coconut source)
                        else:  #109 (line in Coconut source)
                            return _coconut_tail_call_of(_return)(x, rest, end)  #109 (line in Coconut source)




            if _coconut_match_check_0 is False:  #104 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _return:', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)
            return None  #104 (line in Coconut source)

    _coconut_recursive_func_1 = _return  #104 (line in Coconut source)



if TYPE_CHECKING:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def _give_up(frames: T.Any, end: _coconut.typing.Callable[[T.Any], _M]) -> _M:  #112 (line in Coconut source)
        """Goes on with the nearest other choice, if there is one."""  #112 (line in Coconut source)

        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 0:  #115 (line in Coconut source)
            return Stop()  #115 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 2 and _coconut.bool():  #116 (line in Coconut source)
            _coconut_case_item_1 = frames[0]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Else)  #116 (line in Coconut source)
            plan = _coconut_case_item_1.plan  #116 (line in Coconut source)
            _coconut_case_rest_2 = frames[1]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            return machineOf(plan, _coconut_case_rest_2, end)  #116 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 2:  #117 (line in Coconut source)
            _coconut_case_rest_3 = frames[1]  # pyright: ignore[reportGeneralTypeIssues]  #117 (line in Coconut source)
            return _give_up(_coconut_case_rest_3, end)  #117 (line in Coconut source)


        raise _coconut.NotImplementedError  #112 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(frames: T.Any, end: _coconut.typing.Callable[[T.Any], _M]) -> None:  #112 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.tuple) and _coconut.len(frames) == 0 or _coconut.isinstance(frames, _coconut.tuple) and _coconut.len(frames) == 2:  #112 (line in Coconut source)
            pass  #112 (line in Coconut source)
        else:  #112 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(frames, frames if not _coconut.isinstance(frames, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #112 (line in Coconut source)

else:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('1 frames, end', {"frames": 'T.Any', "end": '_coconut.typing.Callable[[T.Any], _M]', "return": '_M'})  #113 (line in Coconut source)
    def _give_up(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        """Goes on with the nearest other choice, if there is one."""  #112 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #112 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #112 (line in Coconut source)
        while True:  #112 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #112 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #112 (line in Coconut source)
            if not _coconut_match_check_1:  #115 (line in Coconut source)
                if _coconut_match_args_len == 2:  #115 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #115 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 0):  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_1 = True  #115 (line in Coconut source)
                if _coconut_match_check_1:  #115 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #115 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _give_up:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)

                    return _coconut_tail_call_of(Stop)()  #115 (line in Coconut source)

            if not _coconut_match_check_1:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #116 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #116 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 2):  #116 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_18[0]  #116 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_18[1]  #116 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_19  #116 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_20, _Else):  #116 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is _Else and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, _Else, '_Else', 1)  #116 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #116 (line in Coconut source)
                                _coconut_match_set_name_plan = _coconut_match_temp_21[0]  #116 (line in Coconut source)
                                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                    _coconut_match_check_1 = True  #116 (line in Coconut source)
                if _coconut_match_check_1:  #116 (line in Coconut source)
                    plan = _coconut_match_set_name_plan  #116 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #116 (line in Coconut source)
                    end = _coconut_match_set_name_end  #116 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #116 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _give_up:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)

                    return _coconut_tail_call_of(machineOf)(plan, rest, end)  #116 (line in Coconut source)

            if not _coconut_match_check_1:  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #117 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("end" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #117 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("end")  #117 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2):  #117 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_22[1]  #117 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_23  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_1 = True  #117 (line in Coconut source)
                if _coconut_match_check_1:  #117 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #117 (line in Coconut source)
                    end = _coconut_match_set_name_end  #117 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #117 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _give_up:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)

                    try:  #117 (line in Coconut source)
                        _coconut_tre_check_0 = _give_up is _coconut_recursive_func_2  #117 (line in Coconut source)
                    except _coconut.NameError:  #117 (line in Coconut source)
                        _coconut_tre_check_0 = False  #117 (line in Coconut source)
                    if _coconut_tre_check_0:  #117 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(rest, end)  #117 (line in Coconut source)
                        continue  #117 (line in Coconut source)
                    else:  #117 (line in Coconut source)
                        return _coconut_tail_call_of(_give_up)(rest, end)  #117 (line in Coconut source)




            if _coconut_match_check_1 is False:  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _give_up:', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)
            return None  #112 (line in Coconut source)

    _coconut_recursive_func_2 = _give_up  #112 (line in Coconut source)



_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #120 (line in Coconut source)

def yield_(x: _coconut_typevar_O_2) -> PlanT[T.Any, _coconut_typevar_O_2, Unit]:  #120 (line in Coconut source)
    """
    yield :: o -> Plan k o ()
    -- gives an output
    """  #124 (line in Coconut source)
    return _Yield(x)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yield_)  #120 (line in Coconut source)


_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def maybeYield(x: Maybe[_coconut_typevar_O_3]) -> PlanT[T.Any, _coconut_typevar_O_3, Unit]:  #128 (line in Coconut source)
    """
    maybeYield :: Maybe o -> Plan k o ()
    -- gives an output, or stops if there isn't one
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(stop, yield_, x)  #133 (line in Coconut source)


#: await :: Category k => Plan (k i) o i
#: -- the next input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeYield)  #128 (line in Coconut source)


await_: PlanT[T.Any, T.Any, T.Any] = _Await(Refl)  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)


def awaits(request: T.Any) -> PlanT[T.Any, T.Any, T.Any]:  #141 (line in Coconut source)
    """
    awaits :: k i -> Plan k o i
    -- what a request, such as a Tee's L or R, gives
    """  #145 (line in Coconut source)
    return _Await(request)  #146 (line in Coconut source)


#: stop :: Plan k o a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(awaits)  #141 (line in Coconut source)


stop: PlanT[T.Any, T.Any, T.Any] = _Fail()  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def exhaust(action: T.Any) -> PlanT[T.Any, T.Any, T.Any]:  #153 (line in Coconut source)
    """
    exhaust :: Monad m => m (Maybe a) -> PlanT k a m ()
    -- the results of an action, until one is Nothing
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(_Lift(action), maybeYield), (lambda _: exhaust(action)))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exhaust)  #153 (line in Coconut source)


class _Result(_coconut.typing.NamedTuple("_Result", [("x", 'T.Any')])):  #161 (line in Coconut source)
    """What runPlan has at the end of a machine."""  #162 (line in Coconut source)


    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('x',)  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        x: T.Any  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #161 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def runPlan(  #165 (line in Coconut source)
    plan: T.Any, done: _coconut.typing.Callable[[T.Any], T.Any], yielded: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #166 (line in Coconut source)
    awaited: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any, T.Any], T.Any], failed: T.Any  #167 (line in Coconut source)
    ) -> T.Any:  #168 (line in Coconut source)
    """
    runPlan :: PlanT k o Identity a -> (a -> r) -> (o -> r -> r) -> (forall z. (z -> r) -> k z -> r -> r) -> r -> r
    -- a fold of a plan that hasn't got any effects
    """  #172 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def _coconut_where_go_0(m: T.Any) -> T.Any:  #174 (line in Coconut source)
        _coconut_case_match_to_1 = m if (isinstance)(m, _Result) else force(m)  #175 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #176 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #176 (line in Coconut source)
            x = _coconut_sentinel  #176 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Result):  #176 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Result and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Result, '_Result', 1)  #176 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #176 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24[0]  #176 (line in Coconut source)
                _coconut_case_match_check_1 = True  #176 (line in Coconut source)
        if _coconut_case_match_check_1:  #176 (line in Coconut source)
            x = _coconut_match_set_name_x  #176 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #176 (line in Coconut source)
            return _coconut_tail_call_of(done)(x)  #177 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #178 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #178 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #178 (line in Coconut source)
                x = _coconut_sentinel  #178 (line in Coconut source)
                rest = _coconut_sentinel  #178 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Yield):  #178 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_1, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                if _coconut_match_temp_25 is not None:  #178 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25[0]  #178 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_25[1]  #178 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #178 (line in Coconut source)
            if _coconut_case_match_check_1:  #178 (line in Coconut source)
                x = _coconut_match_set_name_x  #178 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #178 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #178 (line in Coconut source)
                return _coconut_tail_call_of(yielded)(x, _coconut_where_go_0(rest))  #179 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #180 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #180 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_sentinel  #180 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_sentinel  #180 (line in Coconut source)
                func = _coconut_sentinel  #180 (line in Coconut source)
                request = _coconut_sentinel  #180 (line in Coconut source)
                otherwise = _coconut_sentinel  #180 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Await):  #180 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_1, Await, 'Await', 3)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                if _coconut_match_temp_26 is not None:  #180 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_26[0]  #180 (line in Coconut source)
                    _coconut_match_set_name_request = _coconut_match_temp_26[1]  #180 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_26[2]  #180 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #180 (line in Coconut source)
            if _coconut_case_match_check_1:  #180 (line in Coconut source)
                func = _coconut_match_set_name_func  #180 (line in Coconut source)
                request = _coconut_match_set_name_request  #180 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #180 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #180 (line in Coconut source)
                return _coconut_tail_call_of(awaited)(_coconut_base_compose(func, (_coconut_where_go_0, 0, False)), request, _coconut_where_go_0(otherwise))  #181 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #182 (line in Coconut source)
            return failed  #183 (line in Coconut source)


# Machines from plans:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"T": lambda: T})  #174 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_0)(machineOf(plan, (), T.cast(T.Any, _Result)))  #173 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPlan)  #165 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def construct(plan: T.Any) -> MachineT[T.Any, T.Any]:  #189 (line in Coconut source)
    """
    construct :: Monad m => PlanT k o m a -> MachineT m k o
    -- the machine that a plan is for, which stops at the end of it
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(before)(Stop(), plan)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(construct)  #189 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def repeatedly(plan: T.Any) -> MachineT[T.Any, T.Any]:  #197 (line in Coconut source)
    """
    repeatedly :: Monad m => PlanT k o m a -> MachineT m k o
    -- the machine that does what a plan says again and again
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: machineOf(plan, (), lambda _: repeatedly(plan)))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatedly)  #197 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def unfoldPlan(state: T.Any, plan: _coconut.typing.Callable[[T.Any], T.Any]) -> MachineT[T.Any, T.Any]:  #205 (line in Coconut source)
    """
    unfoldPlan :: Monad m => s -> (s -> PlanT k o m s) -> MachineT m k o
    -- repeatedly, with a state that each time gives to the next one
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: machineOf(plan(state), (), _coconut_complex_partial(unfoldPlan, {1: plan}, 2, ())))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldPlan)  #205 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def before(m: MachineT[T.Any, T.Any], plan: T.Any) -> MachineT[T.Any, T.Any]:  #213 (line in Coconut source)
    """
    before :: Monad m => MachineT m k o -> PlanT k o m a -> MachineT m k o
    -- does what the plan says before the machine
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: machineOf(plan, (), const(m)))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(before)  #213 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def preplan(plan: T.Any) -> MachineT[T.Any, T.Any]:  #221 (line in Coconut source)
    """
    preplan :: Monad m => PlanT k o m (MachineT m k o) -> MachineT m k o
    -- does what the plan says, and then goes on with the machine it results in
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(Later)(lambda: machineOf(plan, (), ident))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preplan)  #221 (line in Coconut source)


def deconstruct(m: MachineT[T.Any, T.Any]) -> PlanT[T.Any, T.Any, T.Any]:  #229 (line in Coconut source)
    """
    deconstruct :: Monad m => MachineT m k (Either a o) -> PlanT k o m a
    -- the plan for a machine, whose result is the first Left that it gives (see
    --  tagDone and finishWith)
    """  #234 (line in Coconut source)
    _coconut_case_match_to_2 = m  #235 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #236 (line in Coconut source)
    if TYPE_CHECKING:  #236 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #236 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #236 (line in Coconut source)
        x = _coconut_sentinel  #236 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Yield):  #236 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #236 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #236 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_temp_27[0]  #236 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_28, Left):  #236 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Left, 'Left', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                if _coconut_match_temp_29 is not None:  #236 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29[0]  #236 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #236 (line in Coconut source)
    if _coconut_case_match_check_2:  #236 (line in Coconut source)
        x = _coconut_match_set_name_x  #236 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #236 (line in Coconut source)
        return _Done(x)  #237 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #238 (line in Coconut source)
        if not TYPE_CHECKING:  #238 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_2, Yield)  #238 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #238 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #238 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #238 (line in Coconut source)
                x = _coconut_sentinel  #238 (line in Coconut source)
                rest = _coconut_sentinel  #238 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Yield):  #238 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_2, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                if _coconut_match_temp_30 is not None:  #238 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30[0]  #238 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_30[1]  #238 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Right):  #238 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Right, 'Right', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #238 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_32[0]  #238 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #238 (line in Coconut source)
            if _coconut_case_match_check_2:  #238 (line in Coconut source)
                x = _coconut_match_set_name_x  #238 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #238 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #238 (line in Coconut source)
            return _Bind(_Yield(x), lambda _: deconstruct(rest))  #239 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #240 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #240 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_sentinel  #240 (line in Coconut source)
                other = _coconut_sentinel  #240 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Yield):  #240 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_2, Yield, 'Yield', 2)  # type: _coconut_matched_fields  #240 (line in Coconut source)
                if _coconut_match_temp_33 is not None:  #240 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_33[0]  #240 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #240 (line in Coconut source)
            if _coconut_case_match_check_2:  #240 (line in Coconut source)
                other = _coconut_match_set_name_other  #240 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #240 (line in Coconut source)
            raise TypeError(f"deconstruct needs a machine of Lefts and Rights, but this gave {other!r}")  #241 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #242 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #242 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #242 (line in Coconut source)
            _coconut_match_set_name_request = _coconut_sentinel  #242 (line in Coconut source)
            _coconut_match_set_name_otherwise = _coconut_sentinel  #242 (line in Coconut source)
            func = _coconut_sentinel  #242 (line in Coconut source)
            request = _coconut_sentinel  #242 (line in Coconut source)
            otherwise = _coconut_sentinel  #242 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Await):  #242 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_2, Await, 'Await', 3)  # type: _coconut_matched_fields  #242 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #242 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_34[0]  #242 (line in Coconut source)
                _coconut_match_set_name_request = _coconut_match_temp_34[1]  #242 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_temp_34[2]  #242 (line in Coconut source)
                _coconut_case_match_check_2 = True  #242 (line in Coconut source)
        if _coconut_case_match_check_2:  #242 (line in Coconut source)
            func = _coconut_match_set_name_func  #242 (line in Coconut source)
            request = _coconut_match_set_name_request  #242 (line in Coconut source)
            otherwise = _coconut_match_set_name_otherwise  #242 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #242 (line in Coconut source)
            return _Bind(_Alt(_Bind(_Await(request), _coconut_base_compose(Just, (_Done, 0, False))), _Done(nothing)), _coconut_lambda_partial(maybe,  #243 (line in Coconut source)
                _Bind(_done, lambda _: deconstruct(otherwise)), _coconut_base_compose(func, (deconstruct, 0, False))))  #244 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #246 (line in Coconut source)
        if TYPE_CHECKING:  #246 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #246 (line in Coconut source)
            _coconut_match_set_name_get = _coconut_sentinel  #246 (line in Coconut source)
            get = _coconut_sentinel  #246 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Later):  #246 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_2, Later, 'Later', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #246 (line in Coconut source)
                _coconut_match_set_name_get = _coconut_match_temp_35[0]  #246 (line in Coconut source)
                _coconut_case_match_check_2 = True  #246 (line in Coconut source)
        if _coconut_case_match_check_2:  #246 (line in Coconut source)
            get = _coconut_match_set_name_get  #246 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #246 (line in Coconut source)
            return _Bind(_done, lambda _: deconstruct(get()))  #247 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #248 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #248 (line in Coconut source)
            action = _coconut_sentinel  #248 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Acting):  #248 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_match_fields(_coconut_case_match_to_2, Acting, 'Acting', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
            if _coconut_match_temp_36 is not None:  #248 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_36[0]  #248 (line in Coconut source)
                _coconut_case_match_check_2 = True  #248 (line in Coconut source)
        if _coconut_case_match_check_2:  #248 (line in Coconut source)
            action = _coconut_match_set_name_action  #248 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #248 (line in Coconut source)
            return _Bind(_Lift(action), deconstruct)  #249 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #250 (line in Coconut source)
        return _Fail()  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deconstruct)  #229 (line in Coconut source)


__all__ = [  #254 (line in Coconut source)
    "repeatedly",  #255 (line in Coconut source)
    "PlanT",  #256 (line in Coconut source)
    "machineOf",  #257 (line in Coconut source)
    "yield_",  #258 (line in Coconut source)
    "maybeYield",  #259 (line in Coconut source)
    "await_",  #260 (line in Coconut source)
    "awaits",  #261 (line in Coconut source)
    "stop",  #262 (line in Coconut source)
    "exhaust",  #263 (line in Coconut source)
    "runPlan",  #264 (line in Coconut source)
    "construct",  #265 (line in Coconut source)
    "unfoldPlan",  #266 (line in Coconut source)
    "before",  #267 (line in Coconut source)
    "preplan",  #268 (line in Coconut source)
    "deconstruct",  #269 (line in Coconut source)
    "Plan"]  #270 (line in Coconut source)
