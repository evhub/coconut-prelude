#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x31420ad7

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../prelude-source/Data/Conduit/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Conduit (the conduit package): streams that are produced, changed, and
consumed a piece at a time.

A ConduitT awaits inputs, yields outputs, runs the effects of an inner monad
with lift, and has a result. .| connects them, and runConduit runs what's
connected:

    from prelude.Data.Conduit import await_, yield_, runConduit, ConduitT
    from prelude.Data.Conduit import operator .|
    import prelude.Data.Conduit.Combinators as C

    @do
    async def pairs() -> ConduitT[int, (int; int), Unit]:
        match (await await_, await await_):
            case (Just(x), Just(y)):
                await yield_((x, y))
                return pairs()
            case _:
                return pure(())

    runConduit(C.yieldMany(count()) .| pairs() .| C.take(2) .| C.print)
    -- an IO action that prints (0,1) and then (2,3)

await_ gives Nothing once there's no more input, so a consumer can return
something at the end, which is what sets conduits apart from Pipes, and
leftover puts an input back for whatever awaits next. (To parse a stream, see
Data.Conduit.Attoparsec.)

Nothing upstream runs until something downstream awaits, and it all stops when
the last stage finishes, so sources can be infinite. Memory use is constant, as
is stack use when the inner monad is stack-safe itself (like IO, or pure). Files
and other resources need to be freed when a stream stops early, so conduits that
open them, such as sourceFile, use bracketP, and run with runConduitRes.

The conduit module (prelude.Conduit) has all of this and all of the combinators,
with a C after the names that Coconut or the Prelude also has: mapC, sumC.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #40 (line in Coconut source)
    import typing as T  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    try:  #40 (line in Coconut source)
        T = _coconut.typing  #40 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #40 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #40 (line in Coconut source)
from copy import copy as _copy  #41 (line in Coconut source)
from itertools import tee as _tee  #42 (line in Coconut source)

from prelude.base.classes import fmap  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.base.classes import Monadic  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.base.classes import pure  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.base.classes import bind  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.base.classes import asTypeOf  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.base.classes import Pure  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.base.classes import liftIO  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.base.classes import lift  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.base.foldable import traverse  #45 (line in Coconut source)
from prelude.base.show import showsPrec  #46 (line in Coconut source)
from prelude.base.types import Unit  #47 (line in Coconut source)
from prelude.base.types import Maybe  #47 (line in Coconut source)
from prelude.base.types import Just  #47 (line in Coconut source)
from prelude.base.types import Nothing  #47 (line in Coconut source)
from prelude.base.types import nothing  #47 (line in Coconut source)
from prelude.base.types import Either  #47 (line in Coconut source)
from prelude.base.types import Left  #47 (line in Coconut source)
from prelude.base.types import Right  #47 (line in Coconut source)
from prelude.Control.Exception import _handled_type  #48 (line in Coconut source)
from prelude.Control.Monad.Catch import ThrowM  #49 (line in Coconut source)
from prelude.Control.Monad.Catch import _catch_type  #49 (line in Coconut source)
from prelude.Control.Monad import forever  #50 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import allocate  #51 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import release  #51 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  #51 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #52 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #52 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #106 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_ConduitT: 'ConduitT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]'  #55 (line in Coconut source)
class _coconut_union_ConduitT(_coconut.union_base, Monadic[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #55 (line in Coconut source)
    """
    data ConduitT i o m r
    -- awaits Is, yields Os, and returns an R: a Monad, MonadTrans, MonadIO,
    --  MonadFail (in the inner monad), and Monoid (one after the other). Build
    --  one from await_, yield_, leftover, lift, and the functions below.
    """  #61 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ConduitT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #55 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ConduitT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #55 (line in Coconut source)
    else:  #55 (line in Coconut source)
        _coconut_union_variants = ('_Return', '_Action', '_Await', '_Yield', '_Leftover', '_Under', '_Resume')  #55 (line in Coconut source)

    @staticmethod  #71 (line in Coconut source)
    def __pure__(x: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #72 (line in Coconut source)
        return _Return(x)  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __lift__(m: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #75 (line in Coconut source)
        return _Action(m)  #75 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #78 (line in Coconut source)
        return _Action(liftIO(io))  #78 (line in Coconut source)


    @staticmethod  #80 (line in Coconut source)
    def __fail__(msg: str) -> ConduitT[T.Any, T.Any, T.Any]:  #81 (line in Coconut source)
        from prelude.base.classes import fail  #82 (line in Coconut source)
        return _Action(fail(msg))  #83 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_S_0]) -> ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_S_0]:  # pyright: ignore[reportGeneralTypeIssues]  #85 (line in Coconut source)
        return _Under(  #85 (line in Coconut source)
            self, _Then(_coconut_base_compose(func, (_Return, 0, False))))  #86 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], ConduitT[T.Any, T.Any, _coconut_typevar_S_1]]) -> ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_S_1]:  # pyright: ignore[reportGeneralTypeIssues]  #89 (line in Coconut source)
        return _Under(self, _Then(func))  #92 (line in Coconut source)


    def __mappend__(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]], other: ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_S_2]) -> ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_S_2]:  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
        return _Under(  #94 (line in Coconut source)
            self, _Then(const(other)))  #95 (line in Coconut source)


    @staticmethod  #98 (line in Coconut source)
    def __mempty__() -> ConduitT[T.Any, T.Any, Unit]:  #99 (line in Coconut source)
        return _Return(())  #99 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __hoist__(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]], nat: _coconut.typing.Callable[[T.Any], T.Any]) -> ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #101 (line in Coconut source)
        return _coconut_tail_call_of(transPipe)(nat, self)  #104 (line in Coconut source)


    def after(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]], source: ConduitT[_coconut_typevar_X_0, _coconut_typevar_I_0, _coconut_typevar_S_3]) -> ConduitT[_coconut_typevar_X_0, _coconut_typevar_O_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #106 (line in Coconut source)
        """p.after(source) = source .| p"""  #107 (line in Coconut source)
        return _Under(self, _Fused(source, (), nothing, None))  #108 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
        return "<ConduitT>"  #110 (line in Coconut source)


# The context that a conduit runs in is a linked list of frames, innermost
#  first, as in Pipes. An await, a yield, or a leftover looks outwards for the
#  first frame that handles it, capturing the frames that it passes, and
#  _Resume puts those back when there's something to go on with.



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #55 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ConduitT'))(_coconut_union_ConduitT)  #55 (line in Coconut source)
if TYPE_CHECKING:  #62 (line in Coconut source)
    class _coconut_data_fields__Return(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #62 (line in Coconut source)
        __match_args__ = ('x',)  #62 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Return[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def x(self) -> 'T.Any':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    class _coconut_data_fields__Return(_coconut.typing.NamedTuple("_Return", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #62 (line in Coconut source)
        __slots__ = ()  #62 (line in Coconut source)
class _Return(_coconut_union_ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut_data_fields__Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('x',)  #62 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        x: T.Any  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #62 (line in Coconut source)
if TYPE_CHECKING:  #63 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #63 (line in Coconut source)
        __match_args__ = ('m',)  #63 (line in Coconut source)
        def __new__(cls, m: 'T.Any') -> '_Action[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def m(self) -> 'T.Any':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.typing.NamedTuple("_Action", [("m", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #63 (line in Coconut source)
        __slots__ = ()  #63 (line in Coconut source)
class _Action(_coconut_union_ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut_data_fields__Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('m',)  #63 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        m: T.Any  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #63 (line in Coconut source)
class _Await(_coconut_union_ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut.collections.namedtuple("_Await", ()), _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ()  #64 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

if TYPE_CHECKING:  #65 (line in Coconut source)
    class _coconut_data_fields__Yield(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #65 (line in Coconut source)
        __match_args__ = ('x',)  #65 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Yield[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
        @_coconut.property  #65 (line in Coconut source)
        def x(self) -> 'T.Any':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    class _coconut_data_fields__Yield(_coconut.typing.NamedTuple("_Yield", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #65 (line in Coconut source)
        __slots__ = ()  #65 (line in Coconut source)
class _Yield(_coconut_union_ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut_data_fields__Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('x',)  #65 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        x: T.Any  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #65 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    class _coconut_data_fields__Leftover(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #66 (line in Coconut source)
        __match_args__ = ('x',)  #66 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Leftover[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def x(self) -> 'T.Any':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    class _coconut_data_fields__Leftover(_coconut.typing.NamedTuple("_Leftover", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #66 (line in Coconut source)
        __slots__ = ()  #66 (line in Coconut source)
class _Leftover(_coconut_union_ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut_data_fields__Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('x',)  #66 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        x: T.Any  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #66 (line in Coconut source)
if TYPE_CHECKING:  #67 (line in Coconut source)
    class _coconut_data_fields__Under(_coconut.typing.Tuple['T.Any', '_Frame'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #67 (line in Coconut source)
        __match_args__ = ('p', 'frame')  #67 (line in Coconut source)
        def __new__(cls, p: 'T.Any', frame: '_Frame') -> '_Under[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def p(self) -> 'T.Any':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def frame(self) -> '_Frame':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    class _coconut_data_fields__Under(_coconut.typing.NamedTuple("_Under", [("p", 'T.Any'), ("frame", '_Frame')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #67 (line in Coconut source)
        __slots__ = ()  #67 (line in Coconut source)
class _Under(_coconut_union_ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut_data_fields__Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('p', 'frame')  #67 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #67 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #67 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        p: T.Any  #67 (line in Coconut source)
        frame: _Frame  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, frame,) = _coconut.data_field_getters(2)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'frame'))  #67 (line in Coconut source)
if TYPE_CHECKING:  #68 (line in Coconut source)
    class _coconut_data_fields__Resume(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #68 (line in Coconut source)
        __match_args__ = ('captured', 'x')  #68 (line in Coconut source)
        def __new__(cls, captured: 'T.Any', x: 'T.Any') -> '_Resume[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def captured(self) -> 'T.Any':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def x(self) -> 'T.Any':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    class _coconut_data_fields__Resume(_coconut.typing.NamedTuple("_Resume", [("captured", 'T.Any'), ("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #68 (line in Coconut source)
        __slots__ = ()  #68 (line in Coconut source)
class _Resume(_coconut_union_ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut_data_fields__Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('captured', 'x')  #68 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #68 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #68 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        captured: T.Any  #68 (line in Coconut source)
        x: T.Any  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captured, x,) = _coconut.data_field_getters(2)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captured', 'x'))  #68 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    ConduitT = _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]]  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    _coconut_union_ConduitT.__union_variants__ = (_Return, _Action, _Await, _Yield, _Leftover, _Under, _Resume)  #55 (line in Coconut source)
    _coconut_union_ConduitT.__union__ = _coconut_union_ConduitT  #55 (line in Coconut source)
    ConduitT = _coconut_union_ConduitT  #55 (line in Coconut source)

class _coconut_union__Frame(_coconut.union_base):  #119 (line in Coconut source)
    """What to do with the result, awaits, yields, or leftovers of a conduit."""  #120 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Then], _coconut.typing.Type[_Fused], _coconut.typing.Type[_Waiting], _coconut.typing.Type[_For], _coconut.typing.Type[_Feed], _coconut.typing.Type[_Step]], ...]]'  #119 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #119 (line in Coconut source)
    else:  #119 (line in Coconut source)
        _coconut_union_variants = ('_Then', '_Fused', '_Waiting', '_For', '_Feed', '_Step')  #119 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #119 (line in Coconut source)
class _Then(_coconut_union__Frame, _coconut.typing.NamedTuple("_Then", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('func',)  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #121 (line in Coconut source)

# around what's downstream, with what's upstream (which has ended if ended is
#  Just its result), a linked list of the inputs that were put back, and
#  what to do with all of that at the end if it isn't None
class _Fused(_coconut_union__Frame, _coconut.typing.NamedTuple("_Fused", [("source", 'T.Any'), ("leftovers", 'T.Any'), ("ended", 'Maybe[T.Any]'), ("finish", 'T.Any')]), _coconut.union_variant):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('source', 'leftovers', 'ended', 'finish')  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        source: T.Any  #126 (line in Coconut source)
        leftovers: T.Any  #126 (line in Coconut source)
        ended: Maybe[T.Any]  #126 (line in Coconut source)
        finish: T.Any  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source, leftovers, ended, finish,) = _coconut.data_field_getters(4)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source', 'leftovers', 'ended', 'finish'))  #126 (line in Coconut source)
# around what's upstream, with the frames of the await that's waiting for it
class _Waiting(_coconut_union__Frame, _coconut.typing.NamedTuple("_Waiting", [("captured", 'T.Any'), ("finish", 'T.Any')]), _coconut.union_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('captured', 'finish')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        captured: T.Any  #128 (line in Coconut source)
        finish: T.Any  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captured, finish,) = _coconut.data_field_getters(2)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captured', 'finish'))  #128 (line in Coconut source)

# replaces yields, or awaits and leftovers
class _For(_coconut_union__Frame, _coconut.typing.NamedTuple("_For", [("body", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #131 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('body',)  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        body: _coconut.typing.Callable[[T.Any], T.Any]  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #131 (line in Coconut source)
class _Feed(_coconut_union__Frame, _coconut.typing.NamedTuple("_Feed", [("source", 'T.Any'), ("back", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('source', 'back')  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        source: T.Any  #132 (line in Coconut source)
        back: _coconut.typing.Callable[[T.Any], T.Any]  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source, back,) = _coconut.data_field_getters(2)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source', 'back'))  #132 (line in Coconut source)

# stops at whatever happens first
class _Step(_coconut_union__Frame, _coconut.collections.namedtuple("_Step", ()), _coconut.union_variant):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ()  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)



if TYPE_CHECKING:  #119 (line in Coconut source)
    _Frame = _Then | _Fused | _Waiting | _For | _Feed | _Step  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_Then, _Fused, _Waiting, _For, _Feed, _Step)  #119 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #119 (line in Coconut source)
    _Frame = _coconut_union__Frame  #119 (line in Coconut source)

_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #138 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #138 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #138 (line in Coconut source)
class _coconut_union_Stepped(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #138 (line in Coconut source)
    """
    How far a conduit got before it did something (what step returns): it
    finished with a result, awaited, yielded x, or put x back; the last three
    come with how to go on from there.
    """  #143 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    if TYPE_CHECKING:  #138 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Stepped[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #138 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Stepped[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #138 (line in Coconut source)
    else:  #138 (line in Coconut source)
        _coconut_union_variants = ('Finished', 'Awaited', 'Yielded', 'PutBack')  #138 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Stepped'))(_coconut_union_Stepped)  #138 (line in Coconut source)
if TYPE_CHECKING:  #144 (line in Coconut source)
    class _coconut_data_fields_Finished(_coconut.typing.Tuple['_coconut_typevar_R_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #144 (line in Coconut source)
        __match_args__ = ('result',)  #144 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_R_1') -> 'Finished[_coconut.typing.Any, _coconut.typing.Any, _coconut_typevar_R_1]':  #144 (line in Coconut source)
            raise _coconut.NotImplementedError()  #144 (line in Coconut source)
        @_coconut.property  #144 (line in Coconut source)
        def result(self) -> '_coconut_typevar_R_1':  #144 (line in Coconut source)
            raise _coconut.NotImplementedError()  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    class _coconut_data_fields_Finished(_coconut.typing.NamedTuple("Finished", [("result", '_coconut_typevar_R_1')]), _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #144 (line in Coconut source)
        __slots__ = ()  #144 (line in Coconut source)
class Finished(_coconut_union_Stepped[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut_data_fields_Finished[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.union_variant):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('result',)  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        result: _coconut_typevar_R_1  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #144 (line in Coconut source)
if TYPE_CHECKING:  #145 (line in Coconut source)
    class _coconut_data_fields_Awaited(_coconut.typing.Tuple['_coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #145 (line in Coconut source)
        __match_args__ = ('resume',)  #145 (line in Coconut source)
        def __new__(cls, resume: '_coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]'):  #145 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #145 (line in Coconut source)
        @_coconut.property  #145 (line in Coconut source)
        def resume(self) -> '_coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]':  #145 (line in Coconut source)
            raise _coconut.NotImplementedError()  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    class _coconut_data_fields_Awaited(_coconut.typing.NamedTuple("Awaited", [("resume", '_coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]')]), _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #145 (line in Coconut source)
        __slots__ = ()  #145 (line in Coconut source)
class Awaited(_coconut_union_Stepped[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut_data_fields_Awaited[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.union_variant):  #145 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('resume',)  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        resume: _coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resume,) = _coconut.data_field_getters(1)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resume',))  #145 (line in Coconut source)
if TYPE_CHECKING:  #146 (line in Coconut source)
    class _coconut_data_fields_Yielded(_coconut.typing.Tuple['_coconut_typevar_O_1', 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #146 (line in Coconut source)
        __match_args__ = ('x', 'rest')  #146 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_O_1', rest: 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]'):  #146 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #146 (line in Coconut source)
        @_coconut.property  #146 (line in Coconut source)
        def x(self) -> '_coconut_typevar_O_1':  #146 (line in Coconut source)
            raise _coconut.NotImplementedError()  #146 (line in Coconut source)
        @_coconut.property  #146 (line in Coconut source)
        def rest(self) -> 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]':  #146 (line in Coconut source)
            raise _coconut.NotImplementedError()  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    class _coconut_data_fields_Yielded(_coconut.typing.NamedTuple("Yielded", [("x", '_coconut_typevar_O_1'), ("rest", 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]')]), _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #146 (line in Coconut source)
        __slots__ = ()  #146 (line in Coconut source)
class Yielded(_coconut_union_Stepped[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut_data_fields_Yielded[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.union_variant):  #146 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('x', 'rest')  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        x: _coconut_typevar_O_1  #146 (line in Coconut source)
        rest: ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, rest,) = _coconut.data_field_getters(2)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'rest'))  #146 (line in Coconut source)
if TYPE_CHECKING:  #147 (line in Coconut source)
    class _coconut_data_fields_PutBack(_coconut.typing.Tuple['_coconut_typevar_I_1', 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #147 (line in Coconut source)
        __match_args__ = ('x', 'rest')  #147 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_I_1', rest: 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]'):  #147 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def x(self) -> '_coconut_typevar_I_1':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def rest(self) -> 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    class _coconut_data_fields_PutBack(_coconut.typing.NamedTuple("PutBack", [("x", '_coconut_typevar_I_1'), ("rest", 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]')]), _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #147 (line in Coconut source)
        __slots__ = ()  #147 (line in Coconut source)
class PutBack(_coconut_union_Stepped[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut_data_fields_PutBack[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.union_variant):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('x', 'rest')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        x: _coconut_typevar_I_1  #147 (line in Coconut source)
        rest: ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, rest,) = _coconut.data_field_getters(2)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'rest'))  #147 (line in Coconut source)


if TYPE_CHECKING:  #138 (line in Coconut source)
    Stepped = _coconut.typing.Union[Finished[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], Awaited[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], Yielded[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], PutBack[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    _coconut_union_Stepped.__union_variants__ = (Finished, Awaited, Yielded, PutBack)  #138 (line in Coconut source)
    _coconut_union_Stepped.__union__ = _coconut_union_Stepped  #138 (line in Coconut source)
    Stepped = _coconut_union_Stepped  #138 (line in Coconut source)

_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #150 (line in Coconut source)
if TYPE_CHECKING:  #150 (line in Coconut source)
    ConduitM = _coconut.TypeAliasType("ConduitM", 'ConduitT[_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_R_2]', type_params=(_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_R_2,))  # type: _coconut.typing.TypeAlias  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    ConduitM = _coconut_type_alias('ConduitM', 'ConduitT[_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_R_2]', _coconut.globals(), None, None, (_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_R_2,))  #150 (line in Coconut source)

#: type Source m o = ConduitT () o m (): yields Os
_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #152 (line in Coconut source)
if TYPE_CHECKING:  #152 (line in Coconut source)
    Source = _coconut.TypeAliasType("Source", 'ConduitT[T.Any, _coconut_typevar_O_3, Unit]', type_params=(_coconut_typevar_O_3,))  # type: _coconut.typing.TypeAlias  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    Source = _coconut_type_alias('Source', 'ConduitT[T.Any, _coconut_typevar_O_3, Unit]', _coconut.globals(), None, None, (_coconut_typevar_O_3,))  #152 (line in Coconut source)

#: type Conduit i m o = ConduitT i o m (): awaits Is and yields Os
_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #154 (line in Coconut source)
_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #154 (line in Coconut source)
if TYPE_CHECKING:  #154 (line in Coconut source)
    Conduit = _coconut.TypeAliasType("Conduit", 'ConduitT[_coconut_typevar_I_3, _coconut_typevar_O_4, Unit]', type_params=(_coconut_typevar_I_3, _coconut_typevar_O_4,))  # type: _coconut.typing.TypeAlias  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    Conduit = _coconut_type_alias('Conduit', 'ConduitT[_coconut_typevar_I_3, _coconut_typevar_O_4, Unit]', _coconut.globals(), None, None, (_coconut_typevar_I_3, _coconut_typevar_O_4,))  #154 (line in Coconut source)

#: type Sink i m r = ConduitT i Void m r: awaits Is and returns an R
_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #156 (line in Coconut source)
if TYPE_CHECKING:  #156 (line in Coconut source)
    Sink = _coconut.TypeAliasType("Sink", 'ConduitT[_coconut_typevar_I_4, T.Any, _coconut_typevar_R_3]', type_params=(_coconut_typevar_I_4, _coconut_typevar_R_3,))  # type: _coconut.typing.TypeAlias  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    Sink = _coconut_type_alias('Sink', 'ConduitT[_coconut_typevar_I_4, T.Any, _coconut_typevar_R_3]', _coconut.globals(), None, None, (_coconut_typevar_I_4, _coconut_typevar_R_3,))  #156 (line in Coconut source)

#: type Producer m o = forall i. ConduitT i o m ()
_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #158 (line in Coconut source)
if TYPE_CHECKING:  #158 (line in Coconut source)
    Producer = _coconut.TypeAliasType("Producer", 'ConduitT[T.Any, _coconut_typevar_O_5, Unit]', type_params=(_coconut_typevar_O_5,))  # type: _coconut.typing.TypeAlias  #158 (line in Coconut source)
else:  #158 (line in Coconut source)
    Producer = _coconut_type_alias('Producer', 'ConduitT[T.Any, _coconut_typevar_O_5, Unit]', _coconut.globals(), None, None, (_coconut_typevar_O_5,))  #158 (line in Coconut source)

#: type Consumer i m r = forall o. ConduitT i o m r
_coconut_typevar_I_5 = _coconut.typing.TypeVar("_coconut_typevar_I_5", infer_variance=True)  #160 (line in Coconut source)
_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #160 (line in Coconut source)
if TYPE_CHECKING:  #160 (line in Coconut source)
    Consumer = _coconut.TypeAliasType("Consumer", 'ConduitT[_coconut_typevar_I_5, T.Any, _coconut_typevar_R_4]', type_params=(_coconut_typevar_I_5, _coconut_typevar_R_4,))  # type: _coconut.typing.TypeAlias  #160 (line in Coconut source)
else:  #160 (line in Coconut source)
    Consumer = _coconut_type_alias('Consumer', 'ConduitT[_coconut_typevar_I_5, T.Any, _coconut_typevar_R_4]', _coconut.globals(), None, None, (_coconut_typevar_I_5, _coconut_typevar_R_4,))  #160 (line in Coconut source)


if TYPE_CHECKING:  #162 (line in Coconut source)
    _C = _coconut.TypeAliasType("_C", 'ConduitT[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    _C = _coconut_type_alias('_C', 'ConduitT[T.Any, T.Any, T.Any]', _coconut.globals())  #162 (line in Coconut source)



@_coconut_tco  #165 (line in Coconut source)
def asConduit(p: T.Any) -> _C:  #165 (line in Coconut source)
    """
    asConduit :: ConduitT i o m r -> ConduitT i o m r
    -- resolves placeholders like pure(x) and lift(m) to ConduitT
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _done)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asConduit)  #165 (line in Coconut source)


_done: ConduitT[T.Any, T.Any, Unit] = _Return(())  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _run(p: _C, frames: T.Any) -> T.Any:  #176 (line in Coconut source)
    """Run p in the given frames, as an action of the inner monad."""  #177 (line in Coconut source)
    while True:  #176 (line in Coconut source)
        _coconut_case_match_to_0 = p  #177 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #179 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #179 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #179 (line in Coconut source)
            x = _coconut_sentinel  #179 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Return):  #179 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Return, '_Return', 1)  #179 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #179 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #179 (line in Coconut source)
                _coconut_case_match_check_0 = True  #179 (line in Coconut source)
        if _coconut_case_match_check_0:  #179 (line in Coconut source)
            x = _coconut_match_set_name_x  #179 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #179 (line in Coconut source)
            return _coconut_tail_call_of(_return)(x, frames)  #180 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #181 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #181 (line in Coconut source)
                _coconut_match_set_name_frame = _coconut_sentinel  #181 (line in Coconut source)
                inner = _coconut_sentinel  #181 (line in Coconut source)
                frame = _coconut_sentinel  #181 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Under):  #181 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Under, '_Under', 2)  #181 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #181 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_1[0]  #181 (line in Coconut source)
                    _coconut_match_set_name_frame = _coconut_match_temp_1[1]  #181 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #181 (line in Coconut source)
            if _coconut_case_match_check_0:  #181 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #181 (line in Coconut source)
                frame = _coconut_match_set_name_frame  #181 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #181 (line in Coconut source)
                try:  #182 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #182 (line in Coconut source)
                except _coconut.NameError:  #182 (line in Coconut source)
                    _coconut_tre_check_0 = False  #182 (line in Coconut source)
                if _coconut_tre_check_0:  #182 (line in Coconut source)
                    (p, frames,) = (asConduit(inner), (frame, frames),)  #182 (line in Coconut source)
                    continue  #182 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asConduit(inner), (frame, frames))  #182 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #183 (line in Coconut source)
                _coconut_match_set_name_captured = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #183 (line in Coconut source)
                captured = _coconut_sentinel  #183 (line in Coconut source)
                value = _coconut_sentinel  #183 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Resume):  #183 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Resume, '_Resume', 2)  #183 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #183 (line in Coconut source)
                    _coconut_match_set_name_captured = _coconut_match_temp_2[0]  #183 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_2[1]  #183 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #183 (line in Coconut source)
            if _coconut_case_match_check_0:  #183 (line in Coconut source)
                captured = _coconut_match_set_name_captured  #183 (line in Coconut source)
                value = _coconut_match_set_name_value  #183 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #183 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(value, captured, frames)  #184 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #185 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Await):  #185 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Await, '_Await', 0)  #185 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #185 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #185 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #185 (line in Coconut source)
                return _coconut_tail_call_of(_await)(frames, ())  #186 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #187 (line in Coconut source)
            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #187 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_sentinel  #187 (line in Coconut source)
                output = _coconut_sentinel  #187 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Yield):  #187 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Yield, '_Yield', 1)  #187 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #187 (line in Coconut source)
                    _coconut_match_set_name_output = _coconut_match_temp_4[0]  #187 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #187 (line in Coconut source)
            if _coconut_case_match_check_0:  #187 (line in Coconut source)
                output = _coconut_match_set_name_output  #187 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #187 (line in Coconut source)
                return _coconut_tail_call_of(_yield)(output, frames, ())  #188 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #189 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #189 (line in Coconut source)
                result = _coconut_sentinel  #189 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Action):  #189 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Action, '_Action', 1)  #189 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #189 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5[0]  #189 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Pure):  #189 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #189 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #189 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_7[0]  #189 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #189 (line in Coconut source)
            if _coconut_case_match_check_0:  #189 (line in Coconut source)
                result = _coconut_match_set_name_result  #189 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #189 (line in Coconut source)
                return _coconut_tail_call_of(_return)(result, frames)  #190 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #191 (line in Coconut source)
            if TYPE_CHECKING:  #191 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #191 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #191 (line in Coconut source)
                m = _coconut_sentinel  #191 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Action):  #191 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Action, '_Action', 1)  #191 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #191 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_8[0]  #191 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #191 (line in Coconut source)
            if _coconut_case_match_check_0:  #191 (line in Coconut source)
                m = _coconut_match_set_name_m  #191 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #191 (line in Coconut source)
                return _coconut_tail_call_of((bind))(m, (lambda y: _return(y, frames)))  #192 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #193 (line in Coconut source)
                _coconut_match_set_name_unused = _coconut_sentinel  #193 (line in Coconut source)
                unused = _coconut_sentinel  #193 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Leftover):  #193 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_0, _Leftover, '_Leftover', 1)  #193 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #193 (line in Coconut source)
                    _coconut_match_set_name_unused = _coconut_match_temp_9[0]  #193 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #193 (line in Coconut source)
            if _coconut_case_match_check_0:  #193 (line in Coconut source)
                unused = _coconut_match_set_name_unused  #193 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #193 (line in Coconut source)
                return _coconut_tail_call_of(_put_back)(unused, frames, ())  #194 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                try: assert not _coconut.isinstance(p, (_Return, _Under, _Resume, _Await, _Yield, _Action, _Leftover))  #195 (line in Coconut source)
                finally: pass  #195 (line in Coconut source)
            raise TypeError(  #196 (line in Coconut source)
                f"not a conduit (use lift(m) for an action of the inner monad): {p!r}")  #197 (line in Coconut source)
        return None  #176 (line in Coconut source)

_coconut_recursive_func_0 = _run  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #176 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def _return(x: T.Any, frames: T.Any) -> T.Any:  #201 (line in Coconut source)
    """Run the frames after the conduit inside them has returned x."""  #202 (line in Coconut source)
    while True:  #201 (line in Coconut source)
        if not frames:  #203 (line in Coconut source)
            return _coconut_tail_call_of(pure)(x)  #204 (line in Coconut source)
        frame, rest = frames  #205 (line in Coconut source)
        _coconut_case_match_to_1 = frame  #206 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #207 (line in Coconut source)
        if TYPE_CHECKING:  #207 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #207 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #207 (line in Coconut source)
            func = _coconut_sentinel  #207 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Then):  #207 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Then and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Then, '_Then', 1)  #207 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #207 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10[0]  #207 (line in Coconut source)
                _coconut_case_match_check_1 = True  #207 (line in Coconut source)
        if _coconut_case_match_check_1:  #207 (line in Coconut source)
            func = _coconut_match_set_name_func  #207 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #207 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asConduit(func(x)), rest)  #208 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #209 (line in Coconut source)
                _coconut_match_set_name_captured = _coconut_sentinel  #209 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #209 (line in Coconut source)
                captured = _coconut_sentinel  #209 (line in Coconut source)
                finish = _coconut_sentinel  #209 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Waiting):  #209 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Waiting and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Waiting, '_Waiting', 2)  #209 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #209 (line in Coconut source)
                    _coconut_match_set_name_captured = _coconut_match_temp_11[0]  #209 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_11[1]  #209 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #209 (line in Coconut source)
            if _coconut_case_match_check_1:  #209 (line in Coconut source)
                captured = _coconut_match_set_name_captured  #209 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #209 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #209 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(  #210 (line in Coconut source)
                    nothing, captured, (_Fused(None, (), Just(x), finish), rest))  #211 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #213 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_leftovers = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_ended = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_at_end = _coconut_sentinel  #213 (line in Coconut source)
                source = _coconut_sentinel  #213 (line in Coconut source)
                leftovers = _coconut_sentinel  #213 (line in Coconut source)
                ended = _coconut_sentinel  #213 (line in Coconut source)
                at_end = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Fused):  #213 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Fused and _coconut.len(_coconut_case_match_to_1) == 4 else _coconut_match_data_fields(_coconut_case_match_to_1, _Fused, '_Fused', 4)  #213 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #213 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_12[0]  #213 (line in Coconut source)
                    _coconut_match_set_name_leftovers = _coconut_match_temp_12[1]  #213 (line in Coconut source)
                    _coconut_match_set_name_ended = _coconut_match_temp_12[2]  #213 (line in Coconut source)
                    _coconut_match_set_name_at_end = _coconut_match_temp_12[3]  #213 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #213 (line in Coconut source)
            if _coconut_case_match_check_1:  #213 (line in Coconut source)
                source = _coconut_match_set_name_source  #213 (line in Coconut source)
                leftovers = _coconut_match_set_name_leftovers  #213 (line in Coconut source)
                ended = _coconut_match_set_name_ended  #213 (line in Coconut source)
                at_end = _coconut_match_set_name_at_end  #213 (line in Coconut source)
            if _coconut_case_match_check_1 and not (at_end is not None):  #213 (line in Coconut source)
                _coconut_case_match_check_1 = False  #213 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #213 (line in Coconut source)
                if TYPE_CHECKING:  #213 (line in Coconut source)
                    assert at_end is not None  #213 (line in Coconut source)
                return _coconut_tail_call_of(_run)(at_end(x, source, leftovers, ended), rest)  #214 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #215 (line in Coconut source)
            if TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #215 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Step):  #215 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Step and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _Step, '_Step', 0)  #215 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #215 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #215 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #215 (line in Coconut source)
                try:  #216 (line in Coconut source)
                    _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #216 (line in Coconut source)
                except _coconut.NameError:  #216 (line in Coconut source)
                    _coconut_tre_check_0 = False  #216 (line in Coconut source)
                if _coconut_tre_check_0:  #216 (line in Coconut source)
                    (x, frames,) = (Finished(x), rest,)  #216 (line in Coconut source)
                    continue  #216 (line in Coconut source)
                else:  #216 (line in Coconut source)
                    return _coconut_tail_call_of(_return)(Finished(x), rest)  #216 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #217 (line in Coconut source)
            try:  #218 (line in Coconut source)
                _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #218 (line in Coconut source)
            except _coconut.NameError:  #218 (line in Coconut source)
                _coconut_tre_check_0 = False  #218 (line in Coconut source)
            if _coconut_tre_check_0:  #218 (line in Coconut source)
                (x, frames,) = (x, rest,)  #218 (line in Coconut source)
                continue  #218 (line in Coconut source)
            else:  #218 (line in Coconut source)
                return _coconut_tail_call_of(_return)(x, rest)  #218 (line in Coconut source)

        return None  #201 (line in Coconut source)

_coconut_recursive_func_1 = _return  #201 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_return)  #201 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _reinstate(x: T.Any, captured: T.Any, frames: T.Any) -> T.Any:  #221 (line in Coconut source)
    """Return x to the captured frames (outermost first), put back around frames."""  #222 (line in Coconut source)
    while True:  #221 (line in Coconut source)
        if not captured:  #223 (line in Coconut source)
            return _coconut_tail_call_of(_return)(x, frames)  #224 (line in Coconut source)
        frame, rest = captured  #225 (line in Coconut source)
        try:  #226 (line in Coconut source)
            _coconut_tre_check_0 = _reinstate is _coconut_recursive_func_2  #226 (line in Coconut source)
        except _coconut.NameError:  #226 (line in Coconut source)
            _coconut_tre_check_0 = False  #226 (line in Coconut source)
        if _coconut_tre_check_0:  #226 (line in Coconut source)
            (x, captured, frames,) = (x, rest, (frame, frames),)  #226 (line in Coconut source)
            continue  #226 (line in Coconut source)
        else:  #226 (line in Coconut source)
            return _coconut_tail_call_of(_reinstate)(x, rest, (frame, frames))  #226 (line in Coconut source)
        return None  #221 (line in Coconut source)







_coconut_recursive_func_2 = _reinstate  #221 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reinstate)  #221 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _await(frames: T.Any, captured: T.Any) -> T.Any:  #234 (line in Coconut source)
    while True:  #234 (line in Coconut source)
        if not frames:  #235 (line in Coconut source)
            return _coconut_tail_call_of(_reinstate)(nothing, captured, ())  #236 (line in Coconut source)
        frame, rest = frames  #237 (line in Coconut source)
        _coconut_case_match_to_2 = frame  #238 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #239 (line in Coconut source)
        if TYPE_CHECKING:  #239 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #239 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Then):  #239 (line in Coconut source)
            _coconut_case_match_check_2 = True  #239 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #239 (line in Coconut source)
            if TYPE_CHECKING:  #239 (line in Coconut source)
                try: assert _coconut.isinstance(frame, _Then)  #239 (line in Coconut source)
                finally: pass  #239 (line in Coconut source)
            try:  #240 (line in Coconut source)
                _coconut_tre_check_0 = _await is _coconut_recursive_func_3  #240 (line in Coconut source)
            except _coconut.NameError:  #240 (line in Coconut source)
                _coconut_tre_check_0 = False  #240 (line in Coconut source)
            if _coconut_tre_check_0:  #240 (line in Coconut source)
                (frames, captured,) = (rest, (frame, captured),)  #240 (line in Coconut source)
                continue  #240 (line in Coconut source)
            else:  #240 (line in Coconut source)
                return _coconut_tail_call_of(_await)(rest, (frame, captured))  #240 (line in Coconut source)


        if _coconut_case_match_check_2 is False:  #242 (line in Coconut source)
            if TYPE_CHECKING:  #242 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #242 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #242 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #242 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #242 (line in Coconut source)
                _coconut_match_set_name_ended = _coconut_sentinel  #242 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #242 (line in Coconut source)
                source = _coconut_sentinel  #242 (line in Coconut source)
                x = _coconut_sentinel  #242 (line in Coconut source)
                xs = _coconut_sentinel  #242 (line in Coconut source)
                ended = _coconut_sentinel  #242 (line in Coconut source)
                finish = _coconut_sentinel  #242 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Fused):  #242 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Fused and _coconut.len(_coconut_case_match_to_2) == 4 else _coconut_match_data_fields(_coconut_case_match_to_2, _Fused, '_Fused', 4)  #242 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #242 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_14[0]  #242 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14[1]  #242 (line in Coconut source)
                    _coconut_match_set_name_ended = _coconut_match_temp_14[2]  #242 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_14[3]  #242 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #242 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #242 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_15[1]  #242 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #242 (line in Coconut source)
            if _coconut_case_match_check_2:  #242 (line in Coconut source)
                source = _coconut_match_set_name_source  #242 (line in Coconut source)
                x = _coconut_match_set_name_x  #242 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #242 (line in Coconut source)
                ended = _coconut_match_set_name_ended  #242 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #242 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #242 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case _Fused(source, (x, xs), ended, finish):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #242 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #242 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(  #243 (line in Coconut source)
                    Just(x), captured, (_Fused(source, xs, ended, finish), rest))  #244 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #246 (line in Coconut source)
            if not TYPE_CHECKING:  #246 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_2, _Fused)  #246 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #246 (line in Coconut source)
                if TYPE_CHECKING:  #246 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #246 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_sentinel  #246 (line in Coconut source)
                    _coconut_match_set_name_at_end = _coconut_sentinel  #246 (line in Coconut source)
                    source = _coconut_sentinel  #246 (line in Coconut source)
                    at_end = _coconut_sentinel  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _Fused):  #246 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Fused and _coconut.len(_coconut_case_match_to_2) == 4 else _coconut_match_data_fields(_coconut_case_match_to_2, _Fused, '_Fused', 4)  #246 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #246 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_16[0]  #246 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[2]  #246 (line in Coconut source)
                        _coconut_match_set_name_at_end = _coconut_match_temp_16[3]  #246 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_17, Nothing):  #246 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #246 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #246 (line in Coconut source)
                if _coconut_case_match_check_2:  #246 (line in Coconut source)
                    source = _coconut_match_set_name_source  #246 (line in Coconut source)
                    at_end = _coconut_match_set_name_at_end  #246 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #246 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asConduit(source), (_Waiting(captured, at_end), rest))  #247 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #249 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #249 (line in Coconut source)
                if TYPE_CHECKING:  #249 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _Fused):  #249 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #249 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #249 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(nothing, captured, frames)  #250 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #252 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_Then, _Fused))  #252 (line in Coconut source)
                finally: pass  #252 (line in Coconut source)
                _coconut_match_set_name_feed = _coconut_sentinel  #252 (line in Coconut source)
                feed = _coconut_sentinel  #252 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Feed):  #252 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Feed and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Feed, '_Feed', 2)  #252 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #252 (line in Coconut source)
                    _coconut_match_set_name_feed = _coconut_match_temp_19[0]  #252 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #252 (line in Coconut source)
            if _coconut_case_match_check_2:  #252 (line in Coconut source)
                feed = _coconut_match_set_name_feed  #252 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #252 (line in Coconut source)
                if TYPE_CHECKING:  #252 (line in Coconut source)
                    try: assert _coconut.isinstance(frame, _Feed)  #252 (line in Coconut source)
                    finally: pass  #252 (line in Coconut source)
                return _coconut_tail_call_of(_run)(  #253 (line in Coconut source)
                    asConduit(feed), (_Then(lambda y: _Under(_Resume(captured, y), frame)), rest))  #254 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #257 (line in Coconut source)
            if TYPE_CHECKING:  #257 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #257 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Step):  #257 (line in Coconut source)
                _coconut_case_match_check_2 = True  #257 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #257 (line in Coconut source)
                return _coconut_tail_call_of(_return)(Awaited(_coconut_partial(_Resume, captured)), rest)  #258 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_Feed, _Step))  #260 (line in Coconut source)
                finally: pass  #260 (line in Coconut source)
            return _coconut_tail_call_of(_await)(rest, (frame, captured))  #261 (line in Coconut source)
        return None  #234 (line in Coconut source)

_coconut_recursive_func_3 = _await  #234 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_await)  #234 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def _yield(x: T.Any, frames: T.Any, captured: T.Any) -> T.Any:  #264 (line in Coconut source)
    while True:  #264 (line in Coconut source)
        if not frames:  #265 (line in Coconut source)
            raise TypeError(  #266 (line in Coconut source)
                "runConduit: the conduit still yields (consume it all with sinkNull or another sink)")  #267 (line in Coconut source)
        frame, rest = frames  #269 (line in Coconut source)
        _coconut_case_match_to_3 = frame  #270 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #271 (line in Coconut source)
        if TYPE_CHECKING:  #271 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #271 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Then):  #271 (line in Coconut source)
            _coconut_case_match_check_3 = True  #271 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                try: assert _coconut.isinstance(frame, _Then)  #271 (line in Coconut source)
                finally: pass  #271 (line in Coconut source)
            try:  #272 (line in Coconut source)
                _coconut_tre_check_0 = _yield is _coconut_recursive_func_4  #272 (line in Coconut source)
            except _coconut.NameError:  #272 (line in Coconut source)
                _coconut_tre_check_0 = False  #272 (line in Coconut source)
            if _coconut_tre_check_0:  #272 (line in Coconut source)
                (x, frames, captured,) = (x, rest, (frame, captured),)  #272 (line in Coconut source)
                continue  #272 (line in Coconut source)
            else:  #272 (line in Coconut source)
                return _coconut_tail_call_of(_yield)(x, rest, (frame, captured))  #272 (line in Coconut source)


        if _coconut_case_match_check_3 is False:  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #274 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #274 (line in Coconut source)
                waiting = _coconut_sentinel  #274 (line in Coconut source)
                finish = _coconut_sentinel  #274 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Waiting):  #274 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Waiting and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Waiting, '_Waiting', 2)  #274 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #274 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_20[0]  #274 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_20[1]  #274 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #274 (line in Coconut source)
            if _coconut_case_match_check_3:  #274 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #274 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #274 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #274 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(  #275 (line in Coconut source)
                    Just(x),  #276 (line in Coconut source)
                    waiting,  #277 (line in Coconut source)
                    (_Fused(_Resume(captured, ()), (), nothing, finish), rest))  #278 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #280 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_Then, _Waiting))  #280 (line in Coconut source)
                finally: pass  #280 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #280 (line in Coconut source)
                body = _coconut_sentinel  #280 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _For):  #280 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _For and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _For, '_For', 1)  #280 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #280 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_21[0]  #280 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #280 (line in Coconut source)
            if _coconut_case_match_check_3:  #280 (line in Coconut source)
                body = _coconut_match_set_name_body  #280 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #280 (line in Coconut source)
                if TYPE_CHECKING:  #280 (line in Coconut source)
                    try: assert _coconut.isinstance(frame, _For)  #280 (line in Coconut source)
                    finally: pass  #280 (line in Coconut source)
                return _coconut_tail_call_of(_run)(  #281 (line in Coconut source)
                    asConduit(body(x)),  #282 (line in Coconut source)
                    (_Then(lambda _: _Under(_Resume(captured, ()), frame)), rest))  #283 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #286 (line in Coconut source)
            if TYPE_CHECKING:  #286 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #286 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Step):  #286 (line in Coconut source)
                _coconut_case_match_check_3 = True  #286 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #286 (line in Coconut source)
                return _coconut_tail_call_of(_return)(Yielded(x, _Resume(captured, ())), rest)  #287 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_For, _Step))  #289 (line in Coconut source)
                finally: pass  #289 (line in Coconut source)
            return _coconut_tail_call_of(_yield)(x, rest, (frame, captured))  #290 (line in Coconut source)
        return None  #264 (line in Coconut source)

_coconut_recursive_func_4 = _yield  #264 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_yield)  #264 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def _put_back(x: T.Any, frames: T.Any, captured: T.Any) -> T.Any:  #293 (line in Coconut source)
    while True:  #293 (line in Coconut source)
        if not frames:  #294 (line in Coconut source)
            return _coconut_tail_call_of(_reinstate)((), captured, ())  #295 (line in Coconut source)
        frame, rest = frames  #296 (line in Coconut source)
        _coconut_case_match_to_4 = frame  #297 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #298 (line in Coconut source)
        if TYPE_CHECKING:  #298 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #298 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Then):  #298 (line in Coconut source)
            _coconut_case_match_check_4 = True  #298 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                try: assert _coconut.isinstance(frame, _Then)  #298 (line in Coconut source)
                finally: pass  #298 (line in Coconut source)
            try:  #299 (line in Coconut source)
                _coconut_tre_check_0 = _put_back is _coconut_recursive_func_5  #299 (line in Coconut source)
            except _coconut.NameError:  #299 (line in Coconut source)
                _coconut_tre_check_0 = False  #299 (line in Coconut source)
            if _coconut_tre_check_0:  #299 (line in Coconut source)
                (x, frames, captured,) = (x, rest, (frame, captured),)  #299 (line in Coconut source)
                continue  #299 (line in Coconut source)
            else:  #299 (line in Coconut source)
                return _coconut_tail_call_of(_put_back)(x, rest, (frame, captured))  #299 (line in Coconut source)


        if _coconut_case_match_check_4 is False:  #301 (line in Coconut source)
            if TYPE_CHECKING:  #301 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #301 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #301 (line in Coconut source)
                _coconut_match_set_name_leftovers = _coconut_sentinel  #301 (line in Coconut source)
                _coconut_match_set_name_ended = _coconut_sentinel  #301 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #301 (line in Coconut source)
                source = _coconut_sentinel  #301 (line in Coconut source)
                leftovers = _coconut_sentinel  #301 (line in Coconut source)
                ended = _coconut_sentinel  #301 (line in Coconut source)
                finish = _coconut_sentinel  #301 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _Fused):  #301 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Fused and _coconut.len(_coconut_case_match_to_4) == 4 else _coconut_match_data_fields(_coconut_case_match_to_4, _Fused, '_Fused', 4)  #301 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #301 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_22[0]  #301 (line in Coconut source)
                    _coconut_match_set_name_leftovers = _coconut_match_temp_22[1]  #301 (line in Coconut source)
                    _coconut_match_set_name_ended = _coconut_match_temp_22[2]  #301 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_22[3]  #301 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #301 (line in Coconut source)
            if _coconut_case_match_check_4:  #301 (line in Coconut source)
                source = _coconut_match_set_name_source  #301 (line in Coconut source)
                leftovers = _coconut_match_set_name_leftovers  #301 (line in Coconut source)
                ended = _coconut_match_set_name_ended  #301 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #301 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #301 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(  #302 (line in Coconut source)
                    (), captured, (_Fused(source, (x, leftovers), ended, finish), rest))  #303 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #305 (line in Coconut source)
            if TYPE_CHECKING:  #305 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #305 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_Then, _Fused))  #305 (line in Coconut source)
                finally: pass  #305 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #305 (line in Coconut source)
                back = _coconut_sentinel  #305 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _Feed):  #305 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Feed and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _Feed, '_Feed', 2)  #305 (line in Coconut source)
                if _coconut_match_temp_23 is not None:  #305 (line in Coconut source)
                    _coconut_match_set_name_back = _coconut_match_temp_23[1]  #305 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #305 (line in Coconut source)
            if _coconut_case_match_check_4:  #305 (line in Coconut source)
                back = _coconut_match_set_name_back  #305 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #305 (line in Coconut source)
                if TYPE_CHECKING:  #305 (line in Coconut source)
                    try: assert _coconut.isinstance(frame, _Feed)  #305 (line in Coconut source)
                    finally: pass  #305 (line in Coconut source)
                return _coconut_tail_call_of(_run)(  #306 (line in Coconut source)
                    asConduit(back(x)),  #307 (line in Coconut source)
                    (_Then(lambda _: _Under(_Resume(captured, ()), frame)), rest))  #308 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #311 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _Step):  #311 (line in Coconut source)
                _coconut_case_match_check_4 = True  #311 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #311 (line in Coconut source)
                return _coconut_tail_call_of(_return)(PutBack(x, _Resume(captured, ())), rest)  #312 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #314 (line in Coconut source)
            if TYPE_CHECKING:  #314 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_Feed, _Step))  #314 (line in Coconut source)
                finally: pass  #314 (line in Coconut source)
            return _coconut_tail_call_of(_put_back)(x, rest, (frame, captured))  #315 (line in Coconut source)
        return None  #293 (line in Coconut source)




_coconut_recursive_func_5 = _put_back  #293 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_back)  #293 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def runConduit(p: ConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #321 (line in Coconut source)
    """
    runConduit :: Monad m => ConduitT () Void m r -> m r
    -- a TypeError if it yields anything
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asConduit(p), ())  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConduit)  #321 (line in Coconut source)


_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #329 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def runConduitPure(p: ConduitT[T.Any, T.Any, _coconut_typevar_R_5]) -> _coconut_typevar_R_5:  #329 (line in Coconut source)
    """
    runConduitPure :: ConduitT () Void Identity r -> r
    -- runs a conduit that doesn't have any effects, except that one that uses
    --  throwM, such as Data.Conduit.Attoparsec's sinkParser, raises the exception
    """  #334 (line in Coconut source)
    m: T.Any = runConduit(p)  #335 (line in Coconut source)
    if (isinstance)(m, ThrowM):  #336 (line in Coconut source)
        raise m.exc  #337 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)((asTypeOf)(m, Identity(None)))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConduitPure)  #329 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def runConduitRes(p: ConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #341 (line in Coconut source)
    """
    runConduitRes :: MonadUnliftIO m => ConduitT () Void (ResourceT m) r -> m r
    -- runs a conduit that uses resources, such as files, and frees them
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(runResourceT)(runConduit(p))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConduitRes)  #341 (line in Coconut source)


_coconut_typevar_I_6 = _coconut.typing.TypeVar("_coconut_typevar_I_6", infer_variance=True)  #349 (line in Coconut source)
_coconut_typevar_O_6 = _coconut.typing.TypeVar("_coconut_typevar_O_6", infer_variance=True)  #349 (line in Coconut source)
_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #349 (line in Coconut source)

def step(p: ConduitT[_coconut_typevar_I_6, _coconut_typevar_O_6, _coconut_typevar_R_6]) -> ConduitT[T.Any, T.Any, Stepped[_coconut_typevar_I_6, _coconut_typevar_O_6, _coconut_typevar_R_6]]:  #349 (line in Coconut source)
    """
    step(p) runs p until it finishes, awaits, yields, or puts something back.
    It's what to write a conduit with when that has to look inside of another
    one, as zipSources does.
    """  #354 (line in Coconut source)
    return _Under(p, _Step())  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(step)  #349 (line in Coconut source)


def through(run: _coconut.typing.Callable[[T.Any], T.Any], go_on: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> _C:  #358 (line in Coconut source)
    """
    through(run, go_on, p) changes the monad that p runs in: p goes up to
    whatever it does next as one action of its own monad, which run turns into
    an action of another, and go_on makes the rest of the conduit from that
    action's result. It's what transPipe and Data.Conduit.Lift are made of.
    """  #364 (line in Coconut source)
    return _Under(_done, _Then(lambda _: _Under(_Action(run(runConduit(step(p)))), _Then(go_on))))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(through)  #358 (line in Coconut source)


if TYPE_CHECKING:  #368 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    def proceed(done: _coconut.typing.Callable[[T.Any], T.Any], again: _coconut.typing.Callable[[T.Any], _C], stepped: Stepped[T.Any, T.Any, T.Any]) -> _C:  #368 (line in Coconut source)
        """
    proceed(done, again, stepped) is the conduit that goes on from stepped, by
    returning done(result), or by doing what it did and then going on with
    again(the rest of the conduit).
    """  #368 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #368 (line in Coconut source)
            if _coconut.isinstance(stepped, Finished) or _coconut.isinstance(stepped, Awaited) or _coconut.isinstance(stepped, Yielded) or _coconut.isinstance(stepped, PutBack):  #368 (line in Coconut source)
                pass  #368 (line in Coconut source)
            else:  #368 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #368 (line in Coconut source)
        if _coconut.isinstance(stepped, Finished):  #379 (line in Coconut source)
            result = stepped.result  #379 (line in Coconut source)
            return _Return(done(result))  #379 (line in Coconut source)
        if _coconut.isinstance(stepped, Awaited):  #380 (line in Coconut source)
            resume = stepped.resume  #380 (line in Coconut source)
            return (bind)(_Await(), (lambda x: again(resume(x))))  #380 (line in Coconut source)
        if _coconut.isinstance(stepped, Yielded):  #381 (line in Coconut source)
            _coconut_case_x_0 = stepped.x  #381 (line in Coconut source)
            _coconut_case_rest_0 = stepped.rest  #381 (line in Coconut source)
            return (bind)(_Yield(_coconut_case_x_0), (lambda _: again(_coconut_case_rest_0)))  #381 (line in Coconut source)
        if _coconut.isinstance(stepped, PutBack):  #382 (line in Coconut source)
            _coconut_case_x_1 = stepped.x  #382 (line in Coconut source)
            _coconut_case_rest_1 = stepped.rest  #382 (line in Coconut source)
            return (bind)(_Leftover(_coconut_case_x_1), (lambda _: again(_coconut_case_rest_1)))  #382 (line in Coconut source)


# Making conduits:


#: await :: Monad m => ConduitT i o m (Maybe i)
#: -- the next input, or Nothing if there won't be any more
        raise _coconut.NotImplementedError  #368 (line in Coconut source)
else:  #368 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    @_coconut_match_params('3 done, again, stepped', {"done": '_coconut.typing.Callable[[T.Any], T.Any]', "again": '_coconut.typing.Callable[[T.Any], _C]', "stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": '_C'})  #373 (line in Coconut source)
    def proceed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #368 (line in Coconut source)
        """
    proceed(done, again, stepped) is the conduit that goes on from stepped, by
    returning done(result), or by doing what it did and then going on with
    again(the rest of the conduit).
    """  #368 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #368 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #368 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #368 (line in Coconut source)
        if not _coconut_match_check_0:  #379 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #379 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[0]  #379 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2]  #379 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Finished):  #379 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Finished and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, Finished, 'Finished', 1)  #379 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #379 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_25[0]  #379 (line in Coconut source)
                        if not _coconut_match_kwargs:  #379 (line in Coconut source)
                            _coconut_match_check_0 = True  #379 (line in Coconut source)
            if _coconut_match_check_0:  #379 (line in Coconut source)
                done = _coconut_match_set_name_done  #379 (line in Coconut source)
                result = _coconut_match_set_name_result  #379 (line in Coconut source)

                return _Return(done(result))  #379 (line in Coconut source)

        if not _coconut_match_check_0:  #380 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #380 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #380 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2]  #380 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Awaited):  #380 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Awaited and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, Awaited, 'Awaited', 1)  #380 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #380 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_27[0]  #380 (line in Coconut source)
                        if not _coconut_match_kwargs:  #380 (line in Coconut source)
                            _coconut_match_check_0 = True  #380 (line in Coconut source)
            if _coconut_match_check_0:  #380 (line in Coconut source)
                again = _coconut_match_set_name_again  #380 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #380 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Await(), (lambda x: again(resume(x))))  #380 (line in Coconut source)

        if not _coconut_match_check_0:  #381 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #381 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #381 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2]  #381 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Yielded):  #381 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Yielded and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, Yielded, 'Yielded', 2)  #381 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #381 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29[0]  #381 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_29[1]  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_0 = True  #381 (line in Coconut source)
            if _coconut_match_check_0:  #381 (line in Coconut source)
                again = _coconut_match_set_name_again  #381 (line in Coconut source)
                x = _coconut_match_set_name_x  #381 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #381 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Yield(x), (lambda _: again(rest)))  #381 (line in Coconut source)

        if not _coconut_match_check_0:  #382 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #382 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #382 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2]  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, PutBack):  #382 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is PutBack and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, PutBack, 'PutBack', 2)  #382 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #382 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[0]  #382 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_31[1]  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_0 = True  #382 (line in Coconut source)
            if _coconut_match_check_0:  #382 (line in Coconut source)
                again = _coconut_match_set_name_again  #382 (line in Coconut source)
                x = _coconut_match_set_name_x  #382 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #382 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Leftover(x), (lambda _: again(rest)))  #382 (line in Coconut source)








        if _coconut_match_check_0 is False:  #368 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def proceed:', _coconut_match_args, _coconut_match_kwargs)  #368 (line in Coconut source)




await_: ConduitT[T.Any, T.Any, Maybe[T.Any]] = _Await()  #390 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)


_coconut_typevar_O_7 = _coconut.typing.TypeVar("_coconut_typevar_O_7", infer_variance=True)  #393 (line in Coconut source)

def yield_(x: _coconut_typevar_O_7) -> ConduitT[T.Any, _coconut_typevar_O_7, Unit]:  #393 (line in Coconut source)
    """
    yield :: Monad m => o -> ConduitT i o m ()
    -- (nothing after it runs if whatever is downstream finishes first)
    """  #397 (line in Coconut source)
    return _Yield(x)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yield_)  #393 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def yieldM(m: T.Any) -> ConduitT[T.Any, T.Any, Unit]:  #401 (line in Coconut source)
    """
    yieldM :: Monad m => m o -> ConduitT i o m ()
    """  #404 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(m), _Yield)  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yieldM)  #401 (line in Coconut source)


_coconut_typevar_I_7 = _coconut.typing.TypeVar("_coconut_typevar_I_7", infer_variance=True)  #408 (line in Coconut source)

def leftover(x: _coconut_typevar_I_7) -> ConduitT[_coconut_typevar_I_7, T.Any, Unit]:  #408 (line in Coconut source)
    """
    leftover :: i -> ConduitT i o m ()
    -- puts an input back, so that it's what the next await gives. It's only for
    --  something that was awaited: it's lost if this is the last conduit that
    --  reads from what's upstream.
    """  #414 (line in Coconut source)
    return _Leftover(x)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftover)  #408 (line in Coconut source)


_coconut_typevar_I_8 = _coconut.typing.TypeVar("_coconut_typevar_I_8", infer_variance=True)  #418 (line in Coconut source)
_coconut_typevar_O_8 = _coconut.typing.TypeVar("_coconut_typevar_O_8", infer_variance=True)  #418 (line in Coconut source)

def awaitForever(func: _coconut.typing.Callable[[_coconut_typevar_I_8], ConduitT[_coconut_typevar_I_8, _coconut_typevar_O_8, T.Any]]) -> ConduitT[_coconut_typevar_I_8, _coconut_typevar_O_8, Unit]:  #418 (line in Coconut source)
    """
    awaitForever :: Monad m => (i -> ConduitT i o m r) -> ConduitT i o m ()
    -- runs func on every input
    """  #422 (line in Coconut source)
    return _Under(_Await(), _Then(_coconut_partial(_for_ever, func)))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(awaitForever)  #418 (line in Coconut source)


if TYPE_CHECKING:  #426 (line in Coconut source)
    def _for_ever(func: _coconut.typing.Callable[[T.Any], _C], x: Maybe[T.Any]) -> _C:  #426 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #428 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #428 (line in Coconut source)
            _coconut_case_x_2 = _coconut.fields_of(Just)(x)[0]  #428 (line in Coconut source)
            return _Under(func(_coconut_case_x_2), _Then(lambda _: awaitForever(func)))  #428 (line in Coconut source)
        return _done  #429 (line in Coconut source)


# The same type covers all of these:

#: toProducer :: Monad m => ConduitT () a m () -> ConduitT i a m ()
else:  #426 (line in Coconut source)
    @_coconut_match_params('2 func, x', {"func": '_coconut.typing.Callable[[T.Any], _C]', "x": 'Maybe[T.Any]', "return": '_C'})  #426 (line in Coconut source)
    def _for_ever(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #426 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #426 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #426 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #426 (line in Coconut source)
        if not _coconut_match_check_1:  #428 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #428 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #428 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #428 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Just):  #428 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Just, 'Just', 1)  # type: _coconut_matched_fields  #428 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #428 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33[0]  #428 (line in Coconut source)
                        if not _coconut_match_kwargs:  #428 (line in Coconut source)
                            _coconut_match_check_1 = True  #428 (line in Coconut source)
            if _coconut_match_check_1:  #428 (line in Coconut source)
                func = _coconut_match_set_name_func  #428 (line in Coconut source)
                x = _coconut_match_set_name_x  #428 (line in Coconut source)

                return _Under(func(x), _Then(lambda _: awaitForever(func)))  #428 (line in Coconut source)

        if not _coconut_match_check_1:  #429 (line in Coconut source)
            if _coconut_match_args_len == 2:  #429 (line in Coconut source)
                if not _coconut_match_kwargs:  #429 (line in Coconut source)
                    _coconut_match_check_1 = True  #429 (line in Coconut source)
            if _coconut_match_check_1:  #429 (line in Coconut source)

                return _done  #429 (line in Coconut source)






        if _coconut_match_check_1 is False:  #426 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _for_ever:', _coconut_match_args, _coconut_match_kwargs)  #426 (line in Coconut source)




toProducer = asConduit  #435 (line in Coconut source)
#: toConsumer :: Monad m => ConduitT a Void m b -> ConduitT a o m b
toConsumer = asConduit  #437 (line in Coconut source)


_coconut_typevar_I_9 = _coconut.typing.TypeVar("_coconut_typevar_I_9", infer_variance=True)  #440 (line in Coconut source)
_coconut_typevar_O_9 = _coconut.typing.TypeVar("_coconut_typevar_O_9", infer_variance=True)  #440 (line in Coconut source)
_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #440 (line in Coconut source)

@_coconut_tco  #440 (line in Coconut source)
def bracketP(  #440 (line in Coconut source)
    acquire: T.Any,  #441 (line in Coconut source)
    free: _coconut.typing.Callable[[T.Any], T.Any],  #442 (line in Coconut source)
    use: _coconut.typing.Callable[[T.Any], ConduitT[_coconut_typevar_I_9, _coconut_typevar_O_9, _coconut_typevar_R_7]]  #443 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_I_9, _coconut_typevar_O_9, _coconut_typevar_R_7]:  #444 (line in Coconut source)
    """
    bracketP :: MonadResource m => IO a -> (a -> IO ()) -> (a -> ConduitT i o m r) -> ConduitT i o m r
    -- bracket, for a conduit in a ResourceT: the resource is freed when use
    --  finishes, or at the end of the ResourceT if it doesn't get that far
    """  #449 (line in Coconut source)
    @_coconut_tco  #450 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #450 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #450 (line in Coconut source)
        _coconut_match_check_2 = False  #450 (line in Coconut source)
        if TYPE_CHECKING:  #450 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_sentinel  #450 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #450 (line in Coconut source)
            key = _coconut_sentinel  #450 (line in Coconut source)
            x = _coconut_sentinel  #450 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #451 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #450 (line in Coconut source)
        if _coconut_match_args_len == 1:  #450 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_args[0]  #450 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #450 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_34[0]  #450 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_34[1]  #450 (line in Coconut source)
                if not _coconut_match_kwargs:  #450 (line in Coconut source)
                    _coconut_match_check_2 = True  #450 (line in Coconut source)
        if _coconut_match_check_2:  #450 (line in Coconut source)
            key = _coconut_match_set_name_key  #450 (line in Coconut source)
            x = _coconut_match_set_name_x  #450 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #450 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_Action(allocate(acquire, free)) `bind` (def ((key, x)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #450 (line in Coconut source)
        if _coconut_match_check_2 is False:  #450 (line in Coconut source)
            raise _coconut_FunctionMatchError('_Action(allocate(acquire, free)) `bind` (def ((key, x)) => (', _coconut_match_args, _coconut_match_kwargs)  #450 (line in Coconut source)
        return _coconut_tail_call_of((bind))(use(x), (lambda result: (bind)(_Action(release(key)), const(_Return(result)))))  #451 (line in Coconut source)

    return _coconut_tail_call_of((bind))(_Action(allocate(acquire, free)), (_coconut_lambda_0))  #450 (line in Coconut source)


# Connecting conduits:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketP)  #440 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #458 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #458 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #458 (line in Coconut source)
_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #458 (line in Coconut source)

@_coconut_tco  #458 (line in Coconut source)
def fuse(  #458 (line in Coconut source)
    source: ConduitT[_coconut_typevar_A_0, _coconut_typevar_B_0, T.Any],  #459 (line in Coconut source)
    sink: ConduitT[_coconut_typevar_B_0, _coconut_typevar_C_0, _coconut_typevar_R_8]  #460 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_0, _coconut_typevar_C_0, _coconut_typevar_R_8]:  #461 (line in Coconut source)
    """
    (.|) :: Monad m => ConduitT a b m () -> ConduitT b c m r -> ConduitT a c m r
    fuse = (.|) = (=$=) = ($=) = (=$)
    -- what source yields is what sink awaits. It all finishes when sink does.
    """  #466 (line in Coconut source)
    return _coconut_tail_call_of(asConduit(sink).after)(source)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuse)  #458 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #470 (line in Coconut source)
_coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #470 (line in Coconut source)

@_coconut_tco  #470 (line in Coconut source)
def connect(  #470 (line in Coconut source)
    source: ConduitT[T.Any, _coconut_typevar_A_1, T.Any],  #471 (line in Coconut source)
    sink: ConduitT[_coconut_typevar_A_1, T.Any, _coconut_typevar_R_9]  #472 (line in Coconut source)
    ) -> T.Any:  #473 (line in Coconut source)
    """
    connect :: Monad m => ConduitT () a m () -> ConduitT a Void m r -> m r
    connect = ($$)
    -- runConduit(source .| sink)
    """  #478 (line in Coconut source)
    return _coconut_tail_call_of(runConduit)(fuse(source, sink))  #479 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #470 (line in Coconut source)


_coconut_op_U2e_U7c = _coconut_op_U3d_U24_U3d = _coconut_op_U24_U3d = _coconut_op_U3d_U24 = fuse  #488 (line in Coconut source)
_coconut_op_U24_U24 = connect  #489 (line in Coconut source)


def _fused_with(finish: T.Any, source: _C, sink: _C) -> _C:  #492 (line in Coconut source)
    return _Under(  #492 (line in Coconut source)
        sink, _Fused(source, (), nothing, finish))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fused_with)  #492 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #497 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #497 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #497 (line in Coconut source)
_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #497 (line in Coconut source)
_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #497 (line in Coconut source)

@_coconut_tco  #497 (line in Coconut source)
def fuseBothMaybe(  #497 (line in Coconut source)
    source: ConduitT[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_R_10], sink: ConduitT[_coconut_typevar_B_1, _coconut_typevar_C_1, _coconut_typevar_S_4]  #498 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_2, _coconut_typevar_C_1, (_coconut.typing.Tuple[Maybe[_coconut_typevar_R_10], _coconut_typevar_S_4])]:  #499 (line in Coconut source)
    """
    fuseBothMaybe :: Monad m => ConduitT a b m r1 -> ConduitT b c m r2 -> ConduitT a c m (Maybe r1, r2)
    -- fuse, with source's result as well if it finished
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of(_fused_with)(  #504 (line in Coconut source)
        lambda result, _rest, _leftovers, ended: _Return((ended, result)), source, sink)  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseBothMaybe)  #497 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #509 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #509 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #509 (line in Coconut source)
_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #509 (line in Coconut source)
_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #509 (line in Coconut source)

@_coconut_tco  #509 (line in Coconut source)
def fuseBoth(source: ConduitT[_coconut_typevar_A_3, _coconut_typevar_B_2, _coconut_typevar_R_11], sink: ConduitT[_coconut_typevar_B_2, _coconut_typevar_C_2, _coconut_typevar_S_5]) -> ConduitT[_coconut_typevar_A_3, _coconut_typevar_C_2, (_coconut.typing.Tuple[_coconut_typevar_R_11, _coconut_typevar_S_5])]:  #509 (line in Coconut source)
    """
    fuseBoth :: Monad m => ConduitT a b m r1 -> ConduitT b c m r2 -> ConduitT a c m (r1, r2)
    -- fuse, with source's result as well: it's run to its end, even if sink
    --  finishes before that
    """  #514 (line in Coconut source)
    return _coconut_tail_call_of(_fused_with)(  #515 (line in Coconut source)
        lambda result, rest, _leftovers, ended: _result_of(rest, ended).__fmap__(  #516 (line in Coconut source)
            lambda x: (x, result)),  #517 (line in Coconut source)
        source,  #519 (line in Coconut source)
        sink)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseBoth)  #509 (line in Coconut source)


if TYPE_CHECKING:  #524 (line in Coconut source)
    def _result_of(source: _C, ended: Maybe[T.Any]) -> _C:  #524 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #526 (line in Coconut source)
        if _coconut.isinstance(ended, Just):  #526 (line in Coconut source)
            x = _coconut.fields_of(Just)(ended)[0]  #526 (line in Coconut source)
            return _Return(x)  #526 (line in Coconut source)
        return _Under(source, _For(const(_done)))  #527 (line in Coconut source)


else:  #524 (line in Coconut source)
    @_coconut_match_params('2 source, ended', {"source": '_C', "ended": 'Maybe[T.Any]', "return": '_C'})  #524 (line in Coconut source)
    def _result_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #524 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #524 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #524 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #524 (line in Coconut source)
        if not _coconut_match_check_3:  #526 (line in Coconut source)
            if _coconut_match_args_len == 2:  #526 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #526 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Just):  #526 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Just, 'Just', 1)  # type: _coconut_matched_fields  #526 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #526 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_36[0]  #526 (line in Coconut source)
                        if not _coconut_match_kwargs:  #526 (line in Coconut source)
                            _coconut_match_check_3 = True  #526 (line in Coconut source)
            if _coconut_match_check_3:  #526 (line in Coconut source)
                x = _coconut_match_set_name_x  #526 (line in Coconut source)

                return _Return(x)  #526 (line in Coconut source)

        if not _coconut_match_check_3:  #527 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("source" not in _coconut_match_kwargs):  #527 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_args[0]  #527 (line in Coconut source)
                if not _coconut_match_kwargs:  #527 (line in Coconut source)
                    _coconut_match_check_3 = True  #527 (line in Coconut source)
            if _coconut_match_check_3:  #527 (line in Coconut source)
                source = _coconut_match_set_name_source  #527 (line in Coconut source)

                return _Under(source, _For(const(_done)))  #527 (line in Coconut source)



        if _coconut_match_check_3 is False:  #524 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result_of:', _coconut_match_args, _coconut_match_kwargs)  #524 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #530 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #530 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #530 (line in Coconut source)
_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #530 (line in Coconut source)

@_coconut_tco  #530 (line in Coconut source)
def fuseUpstream(  #530 (line in Coconut source)
    source: ConduitT[_coconut_typevar_A_4, _coconut_typevar_B_3, _coconut_typevar_R_12],  #531 (line in Coconut source)
    sink: ConduitT[_coconut_typevar_B_3, _coconut_typevar_C_3, T.Any]  #532 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_4, _coconut_typevar_C_3, _coconut_typevar_R_12]:  #533 (line in Coconut source)
    """
    fuseUpstream :: Monad m => ConduitT a b m r -> ConduitT b c m () -> ConduitT a c m r
    -- fuseBoth, with only source's result
    """  #537 (line in Coconut source)
    return _coconut_tail_call_of(fuseBoth(source, sink).__fmap__)(_coconut.operator.itemgetter((0)))  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseUpstream)  #530 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #541 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #541 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #541 (line in Coconut source)
_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #541 (line in Coconut source)

@_coconut_tco  #541 (line in Coconut source)
def fuseReturnLeftovers(  #541 (line in Coconut source)
    source: ConduitT[_coconut_typevar_A_5, _coconut_typevar_B_4, T.Any], sink: ConduitT[_coconut_typevar_B_4, _coconut_typevar_C_4, _coconut_typevar_R_13]  #542 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_5, _coconut_typevar_C_4, (_coconut.typing.Tuple[_coconut_typevar_R_13, T.List[_coconut_typevar_B_4]])]:  #543 (line in Coconut source)
    """
    fuseReturnLeftovers :: Monad m => ConduitT a b m () -> ConduitT b c m r -> ConduitT a c m (r, [b])
    -- fuse, with whatever sink put back at the end
    """  #547 (line in Coconut source)
    return _coconut_tail_call_of(_fused_with)(  #548 (line in Coconut source)
        lambda result, _rest, leftovers, _ended: _Return((result, _cells(leftovers))),  #549 (line in Coconut source)
        source,  #550 (line in Coconut source)
        sink)  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseReturnLeftovers)  #541 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #555 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #555 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #555 (line in Coconut source)
_coconut_typevar_R_14 = _coconut.typing.TypeVar("_coconut_typevar_R_14", infer_variance=True)  #555 (line in Coconut source)

@_coconut_tco  #555 (line in Coconut source)
def fuseLeftovers(  #555 (line in Coconut source)
    func: _coconut.typing.Callable[[T.List[_coconut_typevar_B_5]], _coconut.typing.Iterable[_coconut_typevar_A_6]],  #556 (line in Coconut source)
    source: ConduitT[_coconut_typevar_A_6, _coconut_typevar_B_5, T.Any],  #557 (line in Coconut source)
    sink: ConduitT[_coconut_typevar_B_5, _coconut_typevar_C_5, _coconut_typevar_R_14]  #558 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_6, _coconut_typevar_C_5, _coconut_typevar_R_14]:  #559 (line in Coconut source)
    """
    fuseLeftovers :: Monad m => ([b] -> [a]) -> ConduitT a b m () -> ConduitT b c m r -> ConduitT a c m r
    -- fuse, where func makes what to put back from what sink put back
    """  #563 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #564 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #564 (line in Coconut source)
        _coconut_match_check_4 = False  #564 (line in Coconut source)
        if TYPE_CHECKING:  #564 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_sentinel  #564 (line in Coconut source)
            _coconut_match_set_name_leftovers = _coconut_sentinel  #564 (line in Coconut source)
            result = _coconut_sentinel  #564 (line in Coconut source)
            leftovers = _coconut_sentinel  #564 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #565 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #564 (line in Coconut source)
        if _coconut_match_args_len == 1:  #564 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_args[0]  #564 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_37) == 2):  #564 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_37[0]  #564 (line in Coconut source)
                _coconut_match_set_name_leftovers = _coconut_match_temp_37[1]  #564 (line in Coconut source)
                if not _coconut_match_kwargs:  #564 (line in Coconut source)
                    _coconut_match_check_4 = True  #564 (line in Coconut source)
        if _coconut_match_check_4:  #564 (line in Coconut source)
            result = _coconut_match_set_name_result  #564 (line in Coconut source)
            leftovers = _coconut_match_set_name_leftovers  #564 (line in Coconut source)
        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #564 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fuseReturnLeftovers(source, sink) `bind` (def ((result, leftovers)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #564 (line in Coconut source)
        if _coconut_match_check_4 is False:  #564 (line in Coconut source)
            raise _coconut_FunctionMatchError('fuseReturnLeftovers(source, sink) `bind` (def ((result, leftovers)) => (', _coconut_match_args, _coconut_match_kwargs)  #564 (line in Coconut source)
        return (_Under(_in_order(_Leftover, list(reversed(list(func(leftovers))))), _Then(lambda _: _Return(result))))  #565 (line in Coconut source)

    return _coconut_tail_call_of((bind))(fuseReturnLeftovers(source, sink), (_coconut_lambda_1))  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseLeftovers)  #555 (line in Coconut source)


def _cells(linked: T.Any) -> T.List[T.Any]:  #569 (line in Coconut source)
    return list(unfold(lambda cell: cell or None, linked))  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cells)  #569 (line in Coconut source)


def _in_order(func: _coconut.typing.Callable[[T.Any], _C], xs: T.Any) -> _C:  #572 (line in Coconut source)
    """func on each of xs, which can be any iterable."""  #573 (line in Coconut source)
# every run of the conduit starts from the beginning, so an iterator is
#  shared with a tee object, which is never advanced itself
    shared = _tee(xs, 1)[0] if iter(xs) is xs else xs  #576 (line in Coconut source)
    return _Under(_done, _Then(lambda _: _each(func, _tee(shared, 1)[0])))  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #572 (line in Coconut source)


def _each(func: _coconut.typing.Callable[[T.Any], _C], start: T.Any) -> _C:  #580 (line in Coconut source)
    _coconut_match_to_0 = _copy(start)  #581 (line in Coconut source)
    _coconut_match_check_5 = False  #581 (line in Coconut source)
    if TYPE_CHECKING:  #581 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #581 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #581 (line in Coconut source)
        x = _coconut_sentinel  #581 (line in Coconut source)
        rest = _coconut_sentinel  #581 (line in Coconut source)
    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable)):  #581 (line in Coconut source)
        _coconut_match_temp_38 = _coconut.iter(_coconut_match_to_0)  #581 (line in Coconut source)
        _coconut_match_temp_39 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_38, _coconut.slice(None, 1)))  #581 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_39) == 1:  #581 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_39[0]  #581 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_38  #581 (line in Coconut source)
            _coconut_match_check_5 = True  #581 (line in Coconut source)
    if _coconut_match_check_5:  #581 (line in Coconut source)
        x = _coconut_match_set_name_x  #581 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #581 (line in Coconut source)
    if _coconut_match_check_5:  #581 (line in Coconut source)
        return _Under(func(x), _Then(lambda _: _each(func, _tee(rest, 1)[0])))  #582 (line in Coconut source)
    return _done  #583 (line in Coconut source)


# Running part of a source, and then going on with the rest:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #580 (line in Coconut source)


_coconut_typevar_I_10 = _coconut.typing.TypeVar("_coconut_typevar_I_10", infer_variance=True)  #589 (line in Coconut source)
_coconut_typevar_O_10 = _coconut.typing.TypeVar("_coconut_typevar_O_10", infer_variance=True)  #589 (line in Coconut source)
_coconut_typevar_R_15 = _coconut.typing.TypeVar("_coconut_typevar_R_15", infer_variance=True)  #589 (line in Coconut source)
if TYPE_CHECKING:  #589 (line in Coconut source)
    class _coconut_data_fields_SealedConduitT(_coconut.typing.Tuple['ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]):  #589 (line in Coconut source)
        __match_args__ = ('conduit',)  #589 (line in Coconut source)
        def __new__(cls, conduit: 'ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]'):  #589 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #589 (line in Coconut source)
        @_coconut.property  #589 (line in Coconut source)
        def conduit(self) -> 'ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]':  #589 (line in Coconut source)
            raise _coconut.NotImplementedError()  #589 (line in Coconut source)
else:  #589 (line in Coconut source)
    class _coconut_data_fields_SealedConduitT(_coconut.typing.NamedTuple("SealedConduitT", [("conduit", 'ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]')]), _coconut.typing.Generic[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]):  #589 (line in Coconut source)
        __slots__ = ()  #589 (line in Coconut source)
class SealedConduitT(_coconut_data_fields_SealedConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15], _coconut.typing.Generic[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]):  #589 (line in Coconut source)
    """
    newtype SealedConduitT i o m r
    -- what's left of a conduit that has been run in part
    """  #593 (line in Coconut source)
    __slots__ = ()  #589 (line in Coconut source)
    _coconut_is_data = True  #589 (line in Coconut source)
    __match_args__ = ('conduit',)  #589 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #589 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #589 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #589 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #589 (line in Coconut source)
    def __eq__(self, other):  #589 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #589 (line in Coconut source)
    def __hash__(self):  #589 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #589 (line in Coconut source)
    if not TYPE_CHECKING:  #589 (line in Coconut source)
        conduit: ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]  #589 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #589 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #589 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #589 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #589 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conduit,) = _coconut.data_field_getters(1)  #589 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #589 (line in Coconut source)

    def __repr__(self) -> str:  #594 (line in Coconut source)
        return "<SealedConduitT>"  #594 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('conduit',))  #594 (line in Coconut source)

_coconut_typevar_I_11 = _coconut.typing.TypeVar("_coconut_typevar_I_11", infer_variance=True)  #597 (line in Coconut source)
_coconut_typevar_O_11 = _coconut.typing.TypeVar("_coconut_typevar_O_11", infer_variance=True)  #597 (line in Coconut source)
_coconut_typevar_R_16 = _coconut.typing.TypeVar("_coconut_typevar_R_16", infer_variance=True)  #597 (line in Coconut source)

def sealConduitT(p: ConduitT[_coconut_typevar_I_11, _coconut_typevar_O_11, _coconut_typevar_R_16]) -> SealedConduitT[_coconut_typevar_I_11, _coconut_typevar_O_11, _coconut_typevar_R_16]:  #597 (line in Coconut source)
    """
    sealConduitT :: ConduitT i o m r -> SealedConduitT i o m r
    """  #600 (line in Coconut source)
    return SealedConduitT(asConduit(p))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sealConduitT)  #597 (line in Coconut source)


_coconut_typevar_I_12 = _coconut.typing.TypeVar("_coconut_typevar_I_12", infer_variance=True)  #604 (line in Coconut source)
_coconut_typevar_O_12 = _coconut.typing.TypeVar("_coconut_typevar_O_12", infer_variance=True)  #604 (line in Coconut source)
_coconut_typevar_R_17 = _coconut.typing.TypeVar("_coconut_typevar_R_17", infer_variance=True)  #604 (line in Coconut source)

def unsealConduitT(p: SealedConduitT[_coconut_typevar_I_12, _coconut_typevar_O_12, _coconut_typevar_R_17]) -> ConduitT[_coconut_typevar_I_12, _coconut_typevar_O_12, _coconut_typevar_R_17]:  #604 (line in Coconut source)
    """
    unsealConduitT :: Monad m => SealedConduitT i o m r -> ConduitT i o m r
    """  #607 (line in Coconut source)
    return p.conduit  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsealConduitT)  #604 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #611 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #611 (line in Coconut source)
_coconut_typevar_R_18 = _coconut.typing.TypeVar("_coconut_typevar_R_18", infer_variance=True)  #611 (line in Coconut source)

@_coconut_tco  #611 (line in Coconut source)
def connectResumeConduit(  #611 (line in Coconut source)
    source: SealedConduitT[_coconut_typevar_A_7, _coconut_typevar_B_6, T.Any], sink: ConduitT[_coconut_typevar_B_6, T.Any, _coconut_typevar_R_18]  #612 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_7, T.Any, (_coconut.typing.Tuple[SealedConduitT[_coconut_typevar_A_7, _coconut_typevar_B_6, T.Any], _coconut_typevar_R_18])]:  #613 (line in Coconut source)
    """
    connectResumeConduit :: Monad m => SealedConduitT a b m () -> ConduitT b Void m r -> ConduitT a Void m (SealedConduitT a b m (), r)
    connectResumeConduit = (=$$++)
    -- fuse, with what's left of source
    """  #618 (line in Coconut source)
    @_coconut_tco  #619 (line in Coconut source)
    def _coconut_where_at_end_0(result, rest, leftovers, ended):  #620 (line in Coconut source)
        again = _Return(ended.x) if (isinstance)(ended, Just) else rest  #621 (line in Coconut source)
        left = (  #622 (line in Coconut source)
            (bind)(_in_order(_Yield, _cells(leftovers)), const(again))  #623 (line in Coconut source)
            if leftovers  #624 (line in Coconut source)
            else again)  #625 (line in Coconut source)
        return _coconut_tail_call_of(_Return)((SealedConduitT(left), result))  #627 (line in Coconut source)



    return _coconut_tail_call_of(_fused_with)(_coconut_where_at_end_0, source.conduit, sink)  #619 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectResumeConduit)  #611 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #630 (line in Coconut source)
_coconut_typevar_R_19 = _coconut.typing.TypeVar("_coconut_typevar_R_19", infer_variance=True)  #630 (line in Coconut source)

@_coconut_tco  #630 (line in Coconut source)
def connectResume(  #630 (line in Coconut source)
    source: SealedConduitT[T.Any, _coconut_typevar_A_8, T.Any],  #631 (line in Coconut source)
    sink: ConduitT[_coconut_typevar_A_8, T.Any, _coconut_typevar_R_19]  #632 (line in Coconut source)
    ) -> T.Any:  #633 (line in Coconut source)
    """
    connectResume :: Monad m => SealedConduitT () a m () -> ConduitT a Void m r -> m (SealedConduitT () a m (), r)
    connectResume = ($$++)
    -- connect, with what's left of source
    """  #638 (line in Coconut source)
    return _coconut_tail_call_of(runConduit)(connectResumeConduit(source, sink))  #639 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectResume)  #630 (line in Coconut source)


_coconut_op_U24_U24_U2b_U2b = connectResume  #650 (line in Coconut source)
_coconut_op_U3d_U24_U24_U2b_U2b = connectResumeConduit  #651 (line in Coconut source)


@_coconut_tco  #654 (line in Coconut source)
def _coconut_op_U24_U24_U2b(source: ConduitT[T.Any, T.Any, T.Any], sink: ConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #654 (line in Coconut source)
    """
    ($$+) :: Monad m => ConduitT () a m () -> ConduitT a Void m b -> m (SealedConduitT () a m (), b)
    -- connect, with what's left of source, to go on from with $$++ or $$+-
    """  #658 (line in Coconut source)
    return _coconut_tail_call_of(connectResume)(sealConduitT(source), sink)  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U24_U2b)  #654 (line in Coconut source)


@_coconut_tco  #662 (line in Coconut source)
def _coconut_op_U24_U24_U2b_U2d(source: SealedConduitT[T.Any, T.Any, T.Any], sink: ConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #662 (line in Coconut source)
    """
    ($$+-) :: Monad m => SealedConduitT () a m () -> ConduitT a Void m b -> m b
    -- connects what was left of a source for the last time
    """  #666 (line in Coconut source)
    return _coconut_tail_call_of(connect)(source.conduit, sink)  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U24_U2b_U2d)  #662 (line in Coconut source)


def _coconut_op_U24_U3d_U2b(source: SealedConduitT[T.Any, T.Any, T.Any],  #671 (line in Coconut source)
    p: ConduitT[T.Any, T.Any, T.Any]) -> SealedConduitT[T.Any, T.Any, T.Any]:  #672 (line in Coconut source)
    """
    ($=+) :: Monad m => SealedConduitT () a m () -> ConduitT a b m () -> SealedConduitT () b m ()
    -- fuse, for what's left of a source
    """  #676 (line in Coconut source)
    return SealedConduitT(fuse(source.conduit, p))  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U3d_U2b)  #670 (line in Coconut source)


@_coconut_tco  #680 (line in Coconut source)
def _coconut_op_U3d_U24_U24_U2b(source: ConduitT[T.Any, T.Any, T.Any],  #681 (line in Coconut source)
    sink: ConduitT[T.Any, T.Any, T.Any]) -> ConduitT[T.Any, T.Any, T.Any]:  #682 (line in Coconut source)
    """
    (=$$+) :: Monad m => ConduitT a b m () -> ConduitT b Void m r -> ConduitT a Void m (SealedConduitT a b m (), r)
    -- fuse, with what's left of source, to go on from with =$$++ or =$$+-
    """  #686 (line in Coconut source)
    return _coconut_tail_call_of(connectResumeConduit)(sealConduitT(source), sink)  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U24_U24_U2b)  #680 (line in Coconut source)


@_coconut_tco  #690 (line in Coconut source)
def _coconut_op_U3d_U24_U24_U2b_U2d(source: SealedConduitT[T.Any, T.Any, T.Any],  #691 (line in Coconut source)
    sink: ConduitT[T.Any, T.Any, T.Any]) -> ConduitT[T.Any, T.Any, T.Any]:  #692 (line in Coconut source)
    """
    (=$$+-) :: Monad m => SealedConduitT i o m () -> ConduitT o Void m r -> ConduitT i Void m r
    """  #695 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(source.conduit, sink)  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U24_U24_U2b_U2d)  #690 (line in Coconut source)


@_coconut_tco  #699 (line in Coconut source)
def unconsM(source: SealedConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #699 (line in Coconut source)
    """
    unconsM :: Monad m => SealedConduitT () o m () -> m (Maybe (o, SealedConduitT () o m ()))
    -- the first output, and what's left after it
    """  #703 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda e: Just(e.x) if (isinstance)(e, Right) else nothing, unconsEitherM(source))  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unconsM)  #699 (line in Coconut source)


@_coconut_tco  #707 (line in Coconut source)
def unconsEitherM(source: SealedConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #707 (line in Coconut source)
    """
    unconsEitherM :: Monad m => SealedConduitT () o m r -> m (Either r (o, SealedConduitT () o m r))
    -- unconsM, with the source's result if it has ended
    """  #711 (line in Coconut source)
    if TYPE_CHECKING:  #712 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((x, SealedConduitT(rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #712 (line in Coconut source)
    else:  #712 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #712 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #712 (line in Coconut source)
            _coconut_match_check_6 = False  #712 (line in Coconut source)
            if TYPE_CHECKING:  #712 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #712 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #712 (line in Coconut source)
                x = _coconut_sentinel  #712 (line in Coconut source)
                rest = _coconut_sentinel  #712 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #712 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #712 (line in Coconut source)
            if _coconut_match_args_len == 1:  #712 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #712 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2):  #712 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_40[0]  #712 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_40[1]  #712 (line in Coconut source)
                    if not _coconut_match_kwargs:  #712 (line in Coconut source)
                        _coconut_match_check_6 = True  #712 (line in Coconut source)
            if _coconut_match_check_6:  #712 (line in Coconut source)
                x = _coconut_match_set_name_x  #712 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #712 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #712 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'runConduit(_next_output(source.conduit).__fmap__(fmap$(def ((x, rest)) => (x, SealedConduitT(rest)))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #712 (line in Coconut source)
            if _coconut_match_check_6 is False:  #712 (line in Coconut source)
                raise _coconut_FunctionMatchError('runConduit(_next_output(source.conduit).__fmap__(fmap$(def ((x, rest)) => (x, SealedConduitT(rest)))))', _coconut_match_args, _coconut_match_kwargs)  #712 (line in Coconut source)
            return (x, SealedConduitT(rest))  #712 (line in Coconut source)

    return _coconut_tail_call_of(runConduit)(_next_output(source.conduit).__fmap__(_coconut_lambda_partial(fmap, ((lambda _coconut_lambda_arg_0: ([((x, SealedConduitT(rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))))  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unconsEitherM)  #707 (line in Coconut source)


def _next_output(source: _C) -> ConduitT[T.Any, T.Any, Either[T.Any, (_coconut.typing.Tuple[T.Any, _C])]]:  #715 (line in Coconut source)
    """Runs a source, which gets no input, until it yields."""  #716 (line in Coconut source)
    if TYPE_CHECKING:  #718 (line in Coconut source)
        @_coconut_tco  #718 (line in Coconut source)
        def _coconut_where_as_either_0(stepped: Stepped[T.Any, T.Any, T.Any]) -> Either[T.Any, (_coconut.typing.Tuple[T.Any, _C])]:  #718 (line in Coconut source)

            if _coconut.isinstance(stepped, Finished):  #720 (line in Coconut source)
                _coconut_case_x_3 = stepped.result  #720 (line in Coconut source)
                return Left(_coconut_case_x_3)  #720 (line in Coconut source)
            if _coconut.isinstance(stepped, Yielded):  #721 (line in Coconut source)
                _coconut_case_x_4 = stepped.x  #721 (line in Coconut source)
                rest = stepped.rest  #721 (line in Coconut source)
                return Right((_coconut_case_x_4, rest))  #721 (line in Coconut source)
            raise AssertionError("a source that's fused has all of its input")  #723 (line in Coconut source)


# Changing conduits:


    else:  #718 (line in Coconut source)
        @_coconut_tco  #718 (line in Coconut source)
        @_coconut_match_params('1 stepped', {"stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": 'Either[T.Any, (_coconut.typing.Tuple[T.Any, _C])]'}, closure={"Stepped": lambda: Stepped, "T": lambda: T, "Either": lambda: Either, "_coconut": lambda: _coconut, "_C": lambda: _C})  #719 (line in Coconut source)
        def _coconut_where_as_either_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #718 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #718 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #718 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #718 (line in Coconut source)
            if not _coconut_match_check_7:  #720 (line in Coconut source)
                if _coconut_match_args_len == 1:  #720 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #720 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, Finished):  #720 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Finished and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, Finished, 'Finished', 1)  #720 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #720 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_42[0]  #720 (line in Coconut source)
                            if not _coconut_match_kwargs:  #720 (line in Coconut source)
                                _coconut_match_check_7 = True  #720 (line in Coconut source)
                if _coconut_match_check_7:  #720 (line in Coconut source)
                    x = _coconut_match_set_name_x  #720 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(x)  #720 (line in Coconut source)

            if not _coconut_match_check_7:  #721 (line in Coconut source)
                if _coconut_match_args_len == 1:  #721 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #721 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, Yielded):  #721 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Yielded and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, Yielded, 'Yielded', 2)  #721 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #721 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_44[0]  #721 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_44[1]  #721 (line in Coconut source)
                            if not _coconut_match_kwargs:  #721 (line in Coconut source)
                                _coconut_match_check_7 = True  #721 (line in Coconut source)
                if _coconut_match_check_7:  #721 (line in Coconut source)
                    x = _coconut_match_set_name_x  #721 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #721 (line in Coconut source)

                    return _coconut_tail_call_of(Right)((x, rest))  #721 (line in Coconut source)

            if not _coconut_match_check_7:  #722 (line in Coconut source)
                if _coconut_match_args_len == 1:  #722 (line in Coconut source)
                    if not _coconut_match_kwargs:  #722 (line in Coconut source)
                        _coconut_match_check_7 = True  #722 (line in Coconut source)
                if _coconut_match_check_7:  #722 (line in Coconut source)

                    raise AssertionError("a source that's fused has all of its input")  #723 (line in Coconut source)






            if _coconut_match_check_7 is False:  #718 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def as_either:', _coconut_match_args, _coconut_match_kwargs)  #718 (line in Coconut source)




    return _Under(step(fuse(_done, source)), _Then(_coconut_base_compose(_coconut_where_as_either_0, (_Return, 0, False))))  #717 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_output)  #715 (line in Coconut source)


_coconut_typevar_I_13 = _coconut.typing.TypeVar("_coconut_typevar_I_13", infer_variance=True)  #729 (line in Coconut source)
_coconut_typevar_O_13 = _coconut.typing.TypeVar("_coconut_typevar_O_13", infer_variance=True)  #729 (line in Coconut source)
_coconut_typevar_R_20 = _coconut.typing.TypeVar("_coconut_typevar_R_20", infer_variance=True)  #729 (line in Coconut source)

@_coconut_tco  #729 (line in Coconut source)
def transPipe(nat: _coconut.typing.Callable[[T.Any], T.Any], p: ConduitT[_coconut_typevar_I_13, _coconut_typevar_O_13, _coconut_typevar_R_20]) -> ConduitT[_coconut_typevar_I_13, _coconut_typevar_O_13, _coconut_typevar_R_20]:  #729 (line in Coconut source)
    """
    transPipe :: Monad m => (forall a. m a -> n a) -> ConduitT i o m r -> ConduitT i o n r
    -- changes the inner monad (as hoist does). nat is run once for each part of
    --  the conduit between two awaits or yields, so one that starts a State
    --  starts it anew each time; use Data.Conduit.Lift for that.
    """  #735 (line in Coconut source)
    return _coconut_tail_call_of(through)(nat, _coconut_partial(proceed, ident, _coconut_partial(transPipe, nat)), p)  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transPipe)  #729 (line in Coconut source)


_coconut_typevar_I_14 = _coconut.typing.TypeVar("_coconut_typevar_I_14", infer_variance=True)  #739 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #739 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #739 (line in Coconut source)
_coconut_typevar_R_21 = _coconut.typing.TypeVar("_coconut_typevar_R_21", infer_variance=True)  #739 (line in Coconut source)

def mapOutput(func: _coconut.typing.Callable[[_coconut_typevar_A_9], _coconut_typevar_B_7], p: ConduitT[_coconut_typevar_I_14, _coconut_typevar_A_9, _coconut_typevar_R_21]) -> ConduitT[_coconut_typevar_I_14, _coconut_typevar_B_7, _coconut_typevar_R_21]:  #739 (line in Coconut source)
    """
    mapOutput :: Monad m => (o1 -> o2) -> ConduitT i o1 m r -> ConduitT i o2 m r
    """  #742 (line in Coconut source)
    return _Under(p, _For(_coconut_base_compose(func, (_Yield, 0, False))))  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapOutput)  #739 (line in Coconut source)


_coconut_typevar_I_15 = _coconut.typing.TypeVar("_coconut_typevar_I_15", infer_variance=True)  #746 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #746 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #746 (line in Coconut source)
_coconut_typevar_R_22 = _coconut.typing.TypeVar("_coconut_typevar_R_22", infer_variance=True)  #746 (line in Coconut source)

def mapOutputMaybe(  #746 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_10], Maybe[_coconut_typevar_B_8]],  #747 (line in Coconut source)
    p: ConduitT[_coconut_typevar_I_15, _coconut_typevar_A_10, _coconut_typevar_R_22]  #748 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_I_15, _coconut_typevar_B_8, _coconut_typevar_R_22]:  #749 (line in Coconut source)
    """
    mapOutputMaybe :: Monad m => (o1 -> Maybe o2) -> ConduitT i o1 m r -> ConduitT i o2 m r
    -- leaves out the outputs that func gives Nothing for
    """  #753 (line in Coconut source)
    return _Under(p, _For(_coconut_base_compose(func, (_coconut_partial(_maybe_do, _Yield), 0, False))))  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapOutputMaybe)  #746 (line in Coconut source)


if TYPE_CHECKING:  #757 (line in Coconut source)
    @_coconut_tco  #757 (line in Coconut source)
    def _maybe_do(func: _coconut.typing.Callable[[T.Any], _C], x: Maybe[T.Any]) -> _C:  #757 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #759 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #759 (line in Coconut source)
            _coconut_case_x_5 = _coconut.fields_of(Just)(x)[0]  #759 (line in Coconut source)
            return func(_coconut_case_x_5)  #759 (line in Coconut source)
        return _done  #760 (line in Coconut source)


else:  #757 (line in Coconut source)
    @_coconut_tco  #757 (line in Coconut source)
    @_coconut_match_params('2 func, x', {"func": '_coconut.typing.Callable[[T.Any], _C]', "x": 'Maybe[T.Any]', "return": '_C'})  #758 (line in Coconut source)
    def _maybe_do(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #757 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #757 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #757 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #757 (line in Coconut source)
        if not _coconut_match_check_8:  #759 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #759 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #759 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #759 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Just):  #759 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Just, 'Just', 1)  # type: _coconut_matched_fields  #759 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #759 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_46[0]  #759 (line in Coconut source)
                        if not _coconut_match_kwargs:  #759 (line in Coconut source)
                            _coconut_match_check_8 = True  #759 (line in Coconut source)
            if _coconut_match_check_8:  #759 (line in Coconut source)
                func = _coconut_match_set_name_func  #759 (line in Coconut source)
                x = _coconut_match_set_name_x  #759 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #759 (line in Coconut source)

        if not _coconut_match_check_8:  #760 (line in Coconut source)
            if _coconut_match_args_len == 2:  #760 (line in Coconut source)
                if not _coconut_match_kwargs:  #760 (line in Coconut source)
                    _coconut_match_check_8 = True  #760 (line in Coconut source)
            if _coconut_match_check_8:  #760 (line in Coconut source)

                return _done  #760 (line in Coconut source)



        if _coconut_match_check_8 is False:  #757 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _maybe_do:', _coconut_match_args, _coconut_match_kwargs)  #757 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #763 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #763 (line in Coconut source)
_coconut_typevar_O_14 = _coconut.typing.TypeVar("_coconut_typevar_O_14", infer_variance=True)  #763 (line in Coconut source)
_coconut_typevar_R_23 = _coconut.typing.TypeVar("_coconut_typevar_R_23", infer_variance=True)  #763 (line in Coconut source)

def mapInput(  #763 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_9],  #764 (line in Coconut source)
    back: _coconut.typing.Callable[[_coconut_typevar_B_9], Maybe[_coconut_typevar_A_11]],  #765 (line in Coconut source)
    p: ConduitT[_coconut_typevar_B_9, _coconut_typevar_O_14, _coconut_typevar_R_23]  #766 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_11, _coconut_typevar_O_14, _coconut_typevar_R_23]:  #767 (line in Coconut source)
    """
    mapInput :: Monad m => (i1 -> i2) -> (i2 -> Maybe i1) -> ConduitT i2 o m r -> ConduitT i1 o m r
    -- back is the inverse of func, for inputs that p puts back
    """  #771 (line in Coconut source)
    return _Under(p, _Feed(await_.__fmap__(_coconut_partial(fmap, func)), _coconut_base_compose(back, (_coconut_partial(_maybe_do, _Leftover), 0, False))))  #772 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapInput)  #763 (line in Coconut source)


_coconut_typevar_O_15 = _coconut.typing.TypeVar("_coconut_typevar_O_15", infer_variance=True)  #775 (line in Coconut source)
_coconut_typevar_R_24 = _coconut.typing.TypeVar("_coconut_typevar_R_24", infer_variance=True)  #775 (line in Coconut source)

def mapInputM(  #775 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #776 (line in Coconut source)
    back: _coconut.typing.Callable[[T.Any], T.Any],  #777 (line in Coconut source)
    p: ConduitT[T.Any, _coconut_typevar_O_15, _coconut_typevar_R_24]  #778 (line in Coconut source)
    ) -> ConduitT[T.Any, _coconut_typevar_O_15, _coconut_typevar_R_24]:  #779 (line in Coconut source)
    """
    mapInputM :: Monad m => (i1 -> m i2) -> (i2 -> m (Maybe i1)) -> ConduitT i2 o m r -> ConduitT i1 o m r
    """  #782 (line in Coconut source)
    if TYPE_CHECKING:  #784 (line in Coconut source)
        @_coconut_tco  #784 (line in Coconut source)
        def _coconut_where_changed_0(x: Maybe[T.Any]) -> _C:  #784 (line in Coconut source)

            _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #786 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #786 (line in Coconut source)
                _coconut_case_x_6 = _coconut.fields_of(Just)(x)[0]  #786 (line in Coconut source)
                return _Action(func(_coconut_case_x_6)).__fmap__(Just)  #786 (line in Coconut source)
            return _Return(nothing)  #787 (line in Coconut source)


    else:  #784 (line in Coconut source)
        @_coconut_tco  #784 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #785 (line in Coconut source)
        def _coconut_where_changed_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #784 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #784 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #784 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #784 (line in Coconut source)
            if not _coconut_match_check_9:  #786 (line in Coconut source)
                if _coconut_match_args_len == 1:  #786 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #786 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, Just):  #786 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Just, 'Just', 1)  # type: _coconut_matched_fields  #786 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #786 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_48[0]  #786 (line in Coconut source)
                            if not _coconut_match_kwargs:  #786 (line in Coconut source)
                                _coconut_match_check_9 = True  #786 (line in Coconut source)
                if _coconut_match_check_9:  #786 (line in Coconut source)
                    x = _coconut_match_set_name_x  #786 (line in Coconut source)

                    return _coconut_tail_call_of(_Action(func(x)).__fmap__)(Just)  #786 (line in Coconut source)

            if not _coconut_match_check_9:  #787 (line in Coconut source)
                if _coconut_match_args_len == 1:  #787 (line in Coconut source)
                    if not _coconut_match_kwargs:  #787 (line in Coconut source)
                        _coconut_match_check_9 = True  #787 (line in Coconut source)
                if _coconut_match_check_9:  #787 (line in Coconut source)

                    return _Return(nothing)  #787 (line in Coconut source)



            if _coconut_match_check_9 is False:  #784 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def changed:', _coconut_match_args, _coconut_match_kwargs)  #784 (line in Coconut source)




    return _Under(p, _Feed((bind)(await_, _coconut_where_changed_0), lambda x: (bind)(_Action(back(x)), _coconut_partial(_maybe_do, _Leftover))))  #783 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapInputM)  #775 (line in Coconut source)


_coconut_typevar_I_16 = _coconut.typing.TypeVar("_coconut_typevar_I_16", infer_variance=True)  #790 (line in Coconut source)
_coconut_typevar_O_16 = _coconut.typing.TypeVar("_coconut_typevar_O_16", infer_variance=True)  #790 (line in Coconut source)
_coconut_typevar_R_25 = _coconut.typing.TypeVar("_coconut_typevar_R_25", infer_variance=True)  #790 (line in Coconut source)

@_coconut_tco  #790 (line in Coconut source)
def catchC(  #790 (line in Coconut source)
    p: ConduitT[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_R_25],  #791 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], ConduitT[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_R_25]]  #792 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_R_25]:  #793 (line in Coconut source)
    """
    catchC :: (MonadUnliftIO m, Exception e) => ConduitT i o m r -> (e -> ConduitT i o m r) -> ConduitT i o m r
    -- goes on with handler if p raises an exception (but not if something else
    --  does, up- or downstream). As with catch, handler gets the exceptions of
    --  the type that its parameter is annotated with.
    """  #799 (line in Coconut source)
    return _coconut_tail_call_of(through)(  #800 (line in Coconut source)
        lambda action: _catch_type(  #801 (line in Coconut source)
            _handled_type(handler), fmap(Right, action), _coconut_base_compose(Left, (pure, 0, False))),  #802 (line in Coconut source)
        lambda tried: handler(tried.x) if (isinstance)(tried, Left) else proceed(  #804 (line in Coconut source)
            ident, _coconut_complex_partial(catchC, {1: handler}, 2, ()), tried.x),  #805 (line in Coconut source)
        p)  #807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchC)  #790 (line in Coconut source)


_coconut_typevar_I_17 = _coconut.typing.TypeVar("_coconut_typevar_I_17", infer_variance=True)  #811 (line in Coconut source)
_coconut_typevar_O_17 = _coconut.typing.TypeVar("_coconut_typevar_O_17", infer_variance=True)  #811 (line in Coconut source)
_coconut_typevar_R_26 = _coconut.typing.TypeVar("_coconut_typevar_R_26", infer_variance=True)  #811 (line in Coconut source)

@_coconut_tco  #811 (line in Coconut source)
def handleC(  #811 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], ConduitT[_coconut_typevar_I_17, _coconut_typevar_O_17, _coconut_typevar_R_26]],  #812 (line in Coconut source)
    p: ConduitT[_coconut_typevar_I_17, _coconut_typevar_O_17, _coconut_typevar_R_26]  #813 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_I_17, _coconut_typevar_O_17, _coconut_typevar_R_26]:  #814 (line in Coconut source)
    """
    handleC :: (MonadUnliftIO m, Exception e) => (e -> ConduitT i o m r) -> ConduitT i o m r -> ConduitT i o m r
    """  #817 (line in Coconut source)
    return _coconut_tail_call_of(catchC)(p, handler)  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleC)  #811 (line in Coconut source)


_coconut_typevar_I_18 = _coconut.typing.TypeVar("_coconut_typevar_I_18", infer_variance=True)  #821 (line in Coconut source)
_coconut_typevar_O_18 = _coconut.typing.TypeVar("_coconut_typevar_O_18", infer_variance=True)  #821 (line in Coconut source)
_coconut_typevar_R_27 = _coconut.typing.TypeVar("_coconut_typevar_R_27", infer_variance=True)  #821 (line in Coconut source)

@_coconut_tco  #821 (line in Coconut source)
def tryC(  #821 (line in Coconut source)
    p: ConduitT[_coconut_typevar_I_18, _coconut_typevar_O_18, _coconut_typevar_R_27],  #822 (line in Coconut source)
    exc_type: T.Any=Exception  #823 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_I_18, _coconut_typevar_O_18, Either[T.Any, _coconut_typevar_R_27]]:  #824 (line in Coconut source)
    """
    tryC :: (MonadUnliftIO m, Exception e) => ConduitT i o m r -> ConduitT i o m (Either e r)
    -- Left(e) if p raises an exc_type, as with try_
    """  #828 (line in Coconut source)
    return _coconut_tail_call_of(through)(  #829 (line in Coconut source)
        lambda action: _catch_type(exc_type, fmap(Right, action), _coconut_base_compose(Left, (pure, 0, False))),  #830 (line in Coconut source)
        lambda tried: _Return(tried) if (isinstance)(tried, Left) else proceed(  #831 (line in Coconut source)
            ident, _coconut_complex_partial(tryC, {1: exc_type}, 2, ()), tried.x),  #832 (line in Coconut source)
        p.__fmap__(Right))  #834 (line in Coconut source)


# Conduits next to each other:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryC)  #821 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #841 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #841 (line in Coconut source)

@_coconut_tco  #841 (line in Coconut source)
def zipSources(source1: Source[_coconut_typevar_A_12], source2: Source[_coconut_typevar_B_10]) -> Source[(_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut_typevar_B_10])]:  #841 (line in Coconut source)
    """
    zipSources :: Monad m => ConduitT () a m () -> ConduitT () b m () -> ConduitT () (a, b) m ()
    -- pairs of what each yields, until either of them ends
    """  #845 (line in Coconut source)
    return _coconut_tail_call_of(_zip_sources)(lambda x, y: (x, y), source1, source2)  #846 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipSources)  #841 (line in Coconut source)


@_coconut_tco  #849 (line in Coconut source)
def zipSourcesApp(funcs: Source[T.Any], source: Source[T.Any]) -> Source[T.Any]:  #849 (line in Coconut source)
    """
    zipSourcesApp :: Monad m => ConduitT () (a -> b) m () -> ConduitT () a m () -> ConduitT () b m ()
    """  #852 (line in Coconut source)
    return _coconut_tail_call_of(_zip_sources)(lambda func, x: func(x), funcs, source)  #853 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipSourcesApp)  #849 (line in Coconut source)


@_coconut_tco  #856 (line in Coconut source)
def _zip_sources(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], source1: _C, source2: _C) -> _C:  #856 (line in Coconut source)
    @_coconut_tco  #857 (line in Coconut source)
    def _coconut_where_first_0(output1):  #857 (line in Coconut source)
        if (isinstance)(output1, Left):  #860 (line in Coconut source)
            return _done  #859 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_next_output(source2), _coconut_partial(_coconut_where_second_0, output1.x))  #861 (line in Coconut source)


    @_coconut_match_params('1 _coconut_match_arg_0, output2')  #864 (line in Coconut source)
    def _coconut_where_second_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #864 (line in Coconut source)
        _coconut_match_check_10 = False  #864 (line in Coconut source)
        if TYPE_CHECKING:  #864 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #864 (line in Coconut source)
            _coconut_match_set_name_rest1 = _coconut_sentinel  #864 (line in Coconut source)
            _coconut_match_set_name_output2 = _coconut_sentinel  #864 (line in Coconut source)
            x = _coconut_sentinel  #864 (line in Coconut source)
            rest1 = _coconut_sentinel  #864 (line in Coconut source)
            output2 = _coconut_sentinel  #864 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #864 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #864 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("output2" in _coconut_match_kwargs)):  #864 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_args[0]  #864 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("output2")  #864 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_49) == 2):  #864 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_49[0]  #864 (line in Coconut source)
                _coconut_match_set_name_rest1 = _coconut_match_temp_49[1]  #864 (line in Coconut source)
                _coconut_match_set_name_output2 = _coconut_match_temp_50  #864 (line in Coconut source)
                if not _coconut_match_kwargs:  #864 (line in Coconut source)
                    _coconut_match_check_10 = True  #864 (line in Coconut source)
        if _coconut_match_check_10:  #864 (line in Coconut source)
            x = _coconut_match_set_name_x  #864 (line in Coconut source)
            rest1 = _coconut_match_set_name_rest1  #864 (line in Coconut source)
            output2 = _coconut_match_set_name_output2  #864 (line in Coconut source)
        if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #864 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def second((x, rest1), output2):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #864 (line in Coconut source)
        if _coconut_match_check_10 is False:  #864 (line in Coconut source)
            raise _coconut_FunctionMatchError('def second((x, rest1), output2):', _coconut_match_args, _coconut_match_kwargs)  #864 (line in Coconut source)

        _coconut_match_to_1 = output2  #865 (line in Coconut source)
        _coconut_match_check_11 = False  #865 (line in Coconut source)
        if TYPE_CHECKING:  #865 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #865 (line in Coconut source)
            _coconut_match_set_name_rest2 = _coconut_sentinel  #865 (line in Coconut source)
            y = _coconut_sentinel  #865 (line in Coconut source)
            rest2 = _coconut_sentinel  #865 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Right):  #865 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #865 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #865 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_temp_51[0]  #865 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 2):  #865 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_52[0]  #865 (line in Coconut source)
                    _coconut_match_set_name_rest2 = _coconut_match_temp_52[1]  #865 (line in Coconut source)
                    _coconut_match_check_11 = True  #865 (line in Coconut source)
        if _coconut_match_check_11:  #865 (line in Coconut source)
            y = _coconut_match_set_name_y  #865 (line in Coconut source)
            rest2 = _coconut_match_set_name_rest2  #865 (line in Coconut source)
        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #865 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Right((y, rest2)) in output2:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #865 (line in Coconut source)
        if _coconut_match_check_11:  #865 (line in Coconut source)
            return _Under(  #866 (line in Coconut source)
                _Yield(func(x, y)), _Then(lambda _: _zip_sources(func, rest1, rest2)))  #867 (line in Coconut source)
        return _done  #869 (line in Coconut source)


    if TYPE_CHECKING:  #864 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_second_0)  # type: ignore  #864 (line in Coconut source)
        def _coconut_where_second_0(_coconut_match_arg_0: _coconut.typing.Any, /, output2: _coconut.typing.Any): ...  #864 (line in Coconut source)


    return _coconut_tail_call_of((bind))(_next_output(source1), _coconut_where_first_0)  #857 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zip_sources)  #856 (line in Coconut source)


_coconut_typevar_I_19 = _coconut.typing.TypeVar("_coconut_typevar_I_19", infer_variance=True)  #872 (line in Coconut source)
_coconut_typevar_O_19 = _coconut.typing.TypeVar("_coconut_typevar_O_19", infer_variance=True)  #872 (line in Coconut source)

@_coconut_tco  #872 (line in Coconut source)
def zipConduitApp(  #872 (line in Coconut source)
    funcs: ConduitT[_coconut_typevar_I_19, _coconut_typevar_O_19, T.Any],  #873 (line in Coconut source)
    p: ConduitT[_coconut_typevar_I_19, _coconut_typevar_O_19, T.Any]  #874 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_I_19, _coconut_typevar_O_19, T.Any]:  #875 (line in Coconut source)
    """
    zipConduitApp :: Monad m => ConduitT i o m (x -> y) -> ConduitT i o m x -> ConduitT i o m y
    """  #878 (line in Coconut source)
    return _coconut_tail_call_of(_zip_conduits)(lambda func, x: func(x), funcs, p)  #879 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipConduitApp)  #872 (line in Coconut source)


_coconut_typevar_I_20 = _coconut.typing.TypeVar("_coconut_typevar_I_20", infer_variance=True)  #882 (line in Coconut source)
_coconut_typevar_R_28 = _coconut.typing.TypeVar("_coconut_typevar_R_28", infer_variance=True)  #882 (line in Coconut source)
_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #882 (line in Coconut source)

@_coconut_tco  #882 (line in Coconut source)
def zipSinks(sink1: Sink[_coconut_typevar_I_20, _coconut_typevar_R_28], sink2: Sink[_coconut_typevar_I_20, _coconut_typevar_S_6]) -> Sink[_coconut_typevar_I_20, (_coconut.typing.Tuple[_coconut_typevar_R_28, _coconut_typevar_S_6])]:  #882 (line in Coconut source)
    """
    zipSinks :: Monad m => ConduitT i Void m r -> ConduitT i Void m r' -> ConduitT i Void m (r, r')
    -- gives the same input to both sinks
    """  #886 (line in Coconut source)
    return _coconut_tail_call_of(_zip_conduits)(lambda x, y: (x, y), sink1, sink2)  #887 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipSinks)  #882 (line in Coconut source)


@_coconut_tco  #890 (line in Coconut source)
def _zip_conduits(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], p1: _C, p2: _C) -> _C:  #890 (line in Coconut source)
# (what one of them puts back is only for itself)
    return _coconut_tail_call_of((bind))(_until_await(fuse(_forward, p1)), (lambda stepped1: ((bind)(  #892 (line in Coconut source)
        _until_await(fuse(_forward, p2)),  #893 (line in Coconut source)
        (lambda stepped2: _zip_steps(func, stepped1, stepped2))))))  #894 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zip_conduits)  #890 (line in Coconut source)


if TYPE_CHECKING:  #898 (line in Coconut source)
    @_coconut_tco  #898 (line in Coconut source)
    def _zip_steps(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], stepped1: Stepped[T.Any, T.Any, T.Any], stepped2: Stepped[T.Any, T.Any, T.Any]) -> _C:  #898 (line in Coconut source)

        _coconut_case_item_0 = stepped1  #904 (line in Coconut source)
        _coconut_case_item_1 = stepped2  #904 (line in Coconut source)
        if _coconut.bool():  #904 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Finished)  #904 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Finished)  #904 (line in Coconut source)
            _coconut_case_x_7 = _coconut_case_item_0.result  #904 (line in Coconut source)
            y = _coconut_case_item_1.result  #904 (line in Coconut source)
            return _Return(func(_coconut_case_x_7, y))  #904 (line in Coconut source)
        return _await_with(lambda x:  #905 (line in Coconut source)
            ((bind)(  #907 (line in Coconut source)
            _go_on(stepped1, x),  #906 (line in Coconut source)
                (lambda next1: (bind)(_go_on(stepped2, x), (lambda next2: _zip_steps(func, next1, next2)))))))  #908 (line in Coconut source)


else:  #898 (line in Coconut source)
    @_coconut_tco  #898 (line in Coconut source)
    @_coconut_match_params('0 func, stepped1, stepped2', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "stepped1": 'Stepped[T.Any, T.Any, T.Any]', "stepped2": 'Stepped[T.Any, T.Any, T.Any]', "return": '_C'})  #899 (line in Coconut source)
    def _zip_steps(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #898 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #898 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #898 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #898 (line in Coconut source)
        if not _coconut_match_check_12:  #904 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #904 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #904 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1]  #904 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2]  #904 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_53, Finished)) and (_coconut.isinstance(_coconut_match_temp_54, Finished)):  #904 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Finished and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, Finished, 'Finished', 1)  #904 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is Finished and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, Finished, 'Finished', 1)  #904 (line in Coconut source)
                    if (_coconut_match_temp_55 is not None) and (_coconut_match_temp_56 is not None):  #904 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_55[0]  #904 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_56[0]  #904 (line in Coconut source)
                        if not _coconut_match_kwargs:  #904 (line in Coconut source)
                            _coconut_match_check_12 = True  #904 (line in Coconut source)
            if _coconut_match_check_12:  #904 (line in Coconut source)
                func = _coconut_match_set_name_func  #904 (line in Coconut source)
                x = _coconut_match_set_name_x  #904 (line in Coconut source)
                y = _coconut_match_set_name_y  #904 (line in Coconut source)

                return _Return(func(x, y))  #904 (line in Coconut source)

        if not _coconut_match_check_12:  #905 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("stepped1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("stepped2" in _coconut_match_kwargs)):  #905 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #905 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("stepped1")  #905 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("stepped2")  #905 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_57  #905 (line in Coconut source)
                _coconut_match_set_name_stepped1 = _coconut_match_temp_58  #905 (line in Coconut source)
                _coconut_match_set_name_stepped2 = _coconut_match_temp_59  #905 (line in Coconut source)
                if not _coconut_match_kwargs:  #905 (line in Coconut source)
                    _coconut_match_check_12 = True  #905 (line in Coconut source)
            if _coconut_match_check_12:  #905 (line in Coconut source)
                func = _coconut_match_set_name_func  #905 (line in Coconut source)
                stepped1 = _coconut_match_set_name_stepped1  #905 (line in Coconut source)
                stepped2 = _coconut_match_set_name_stepped2  #905 (line in Coconut source)

                return _coconut_tail_call_of(_await_with)(lambda x:  #905 (line in Coconut source)
                    ((bind)(  #907 (line in Coconut source)
                    _go_on(stepped1, x),  #906 (line in Coconut source)
                        (lambda next1: (bind)(_go_on(stepped2, x), (lambda next2: _zip_steps(func, next1, next2)))))))  #908 (line in Coconut source)



        if _coconut_match_check_12 is False:  #898 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zip_steps:', _coconut_match_args, _coconut_match_kwargs)  #898 (line in Coconut source)




def _await_with(func: _coconut.typing.Callable[[Maybe[T.Any]], _C]) -> _C:  #913 (line in Coconut source)
    return _Under(_Await(), _Then(func))  #913 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_await_with)  #913 (line in Coconut source)


if TYPE_CHECKING:  #916 (line in Coconut source)
    @_coconut_tco  #916 (line in Coconut source)
    def _go_on(stepped: Stepped[T.Any, T.Any, T.Any], x: Maybe[T.Any]) -> _C:  #916 (line in Coconut source)

        if _coconut.isinstance(stepped, Awaited):  #918 (line in Coconut source)
            resume = stepped.resume  #918 (line in Coconut source)
            return _until_await(resume(x))  #918 (line in Coconut source)
        return _Return(stepped)  #919 (line in Coconut source)


else:  #916 (line in Coconut source)
    @_coconut_tco  #916 (line in Coconut source)
    @_coconut_match_params('0 stepped, x', {"stepped": 'Stepped[T.Any, T.Any, T.Any]', "x": 'Maybe[T.Any]', "return": '_C'})  #917 (line in Coconut source)
    def _go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #916 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #916 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #916 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #916 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #916 (line in Coconut source)
        if not _coconut_match_check_13:  #918 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #918 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #918 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #918 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #918 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Awaited):  #918 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is Awaited and _coconut.len(_coconut_match_temp_60) == 1 else _coconut_match_data_fields(_coconut_match_temp_60, Awaited, 'Awaited', 1)  #918 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_61  #918 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #918 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_62[0]  #918 (line in Coconut source)
                        if not _coconut_match_kwargs:  #918 (line in Coconut source)
                            _coconut_match_check_13 = True  #918 (line in Coconut source)
            if _coconut_match_check_13:  #918 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #918 (line in Coconut source)
                x = _coconut_match_set_name_x  #918 (line in Coconut source)

                return _coconut_tail_call_of(_until_await)(resume(x))  #918 (line in Coconut source)

        if not _coconut_match_check_13:  #919 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #919 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("stepped" not in _coconut_match_kwargs):  #919 (line in Coconut source)
                _coconut_match_set_name_stepped = _coconut_match_args[0]  #919 (line in Coconut source)
                if not _coconut_match_kwargs:  #919 (line in Coconut source)
                    _coconut_match_check_13 = True  #919 (line in Coconut source)
            if _coconut_match_check_13:  #919 (line in Coconut source)
                stepped = _coconut_match_set_name_stepped  #919 (line in Coconut source)

                return _Return(stepped)  #919 (line in Coconut source)



        if _coconut_match_check_13 is False:  #916 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _go_on:', _coconut_match_args, _coconut_match_kwargs)  #916 (line in Coconut source)




def _until_await(p: _C) -> _C:  #922 (line in Coconut source)
    """step(p), but yields what p does until it awaits or finishes."""  #923 (line in Coconut source)
    if TYPE_CHECKING:  #925 (line in Coconut source)
        def _coconut_where_passed_on_0(stepped: Stepped[T.Any, T.Any, T.Any]) -> _C:  #925 (line in Coconut source)

            if _coconut.isinstance(stepped, Yielded):  #927 (line in Coconut source)
                x = stepped.x  #927 (line in Coconut source)
                rest = stepped.rest  #927 (line in Coconut source)
                return _Under(_Yield(x), _Then(lambda _: _until_await(rest)))  #927 (line in Coconut source)
            return _Return(stepped)  #928 (line in Coconut source)


    else:  #925 (line in Coconut source)
        @_coconut_match_params('0 stepped', {"stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": '_C'}, closure={"Stepped": lambda: Stepped, "T": lambda: T, "_C": lambda: _C})  #925 (line in Coconut source)
        def _coconut_where_passed_on_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #925 (line in Coconut source)

            _coconut_match_check_14 = False  # type: _coconut.bool  #925 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #925 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #925 (line in Coconut source)
            if not _coconut_match_check_14:  #927 (line in Coconut source)
                if _coconut_match_args_len == 1:  #927 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0]  #927 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_63, Yielded):  #927 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is Yielded and _coconut.len(_coconut_match_temp_63) == 2 else _coconut_match_data_fields(_coconut_match_temp_63, Yielded, 'Yielded', 2)  #927 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #927 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_64[0]  #927 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_64[1]  #927 (line in Coconut source)
                            if not _coconut_match_kwargs:  #927 (line in Coconut source)
                                _coconut_match_check_14 = True  #927 (line in Coconut source)
                if _coconut_match_check_14:  #927 (line in Coconut source)
                    x = _coconut_match_set_name_x  #927 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #927 (line in Coconut source)

                    return _Under(_Yield(x), _Then(lambda _: _until_await(rest)))  #927 (line in Coconut source)

            if not _coconut_match_check_14:  #928 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("stepped" in _coconut_match_kwargs)):  #928 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("stepped")  #928 (line in Coconut source)
                    _coconut_match_set_name_stepped = _coconut_match_temp_65  #928 (line in Coconut source)
                    if not _coconut_match_kwargs:  #928 (line in Coconut source)
                        _coconut_match_check_14 = True  #928 (line in Coconut source)
                if _coconut_match_check_14:  #928 (line in Coconut source)
                    stepped = _coconut_match_set_name_stepped  #928 (line in Coconut source)

                    return _Return(stepped)  #928 (line in Coconut source)



            if _coconut_match_check_14 is False:  #925 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def passed_on:', _coconut_match_args, _coconut_match_kwargs)  #925 (line in Coconut source)




    return _Under(step(p), _Then(_coconut_where_passed_on_0))  #924 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_await)  #922 (line in Coconut source)


_forward: _C = awaitForever(_Yield)  #931 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #931 (line in Coconut source)


_coconut_typevar_O_20 = _coconut.typing.TypeVar("_coconut_typevar_O_20", infer_variance=True)  #934 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #942 (line in Coconut source)
if TYPE_CHECKING:  #934 (line in Coconut source)
    class _coconut_data_fields_ZipSource(_coconut.typing.Tuple['ConduitT[T.Any, _coconut_typevar_O_20, Unit]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_20]):  #934 (line in Coconut source)
        __match_args__ = ('getZipSource',)  #934 (line in Coconut source)
        def __new__(cls, getZipSource: 'ConduitT[T.Any, _coconut_typevar_O_20, Unit]'):  #934 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #934 (line in Coconut source)
        @_coconut.property  #934 (line in Coconut source)
        def getZipSource(self) -> 'ConduitT[T.Any, _coconut_typevar_O_20, Unit]':  #934 (line in Coconut source)
            raise _coconut.NotImplementedError()  #934 (line in Coconut source)
else:  #934 (line in Coconut source)
    class _coconut_data_fields_ZipSource(_coconut.typing.NamedTuple("ZipSource", [("getZipSource", 'ConduitT[T.Any, _coconut_typevar_O_20, Unit]')]), _coconut.typing.Generic[_coconut_typevar_O_20]):  #934 (line in Coconut source)
        __slots__ = ()  #934 (line in Coconut source)
class ZipSource(_coconut_data_fields_ZipSource[_coconut_typevar_O_20], _coconut.typing.Generic[_coconut_typevar_O_20]):  #934 (line in Coconut source)
    """
    newtype ZipSource m o = ZipSource {getZipSource :: ConduitT () o m ()}
    -- an Applicative that combines what sources yield, until one of them ends
    """  #938 (line in Coconut source)
    __slots__ = ()  #934 (line in Coconut source)
    _coconut_is_data = True  #934 (line in Coconut source)
    __match_args__ = ('getZipSource',)  #934 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #934 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #934 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #934 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #934 (line in Coconut source)
    def __eq__(self, other):  #934 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #934 (line in Coconut source)
    def __hash__(self):  #934 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #934 (line in Coconut source)
    if not TYPE_CHECKING:  #934 (line in Coconut source)
        getZipSource: ConduitT[T.Any, _coconut_typevar_O_20, Unit]  #934 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #934 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #934 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #934 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #934 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #934 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getZipSource,) = _coconut.data_field_getters(1)  #934 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #934 (line in Coconut source)

    @staticmethod  #939 (line in Coconut source)
    def __pure__(x: T.Any) -> ZipSource[T.Any]:  #940 (line in Coconut source)
        return ZipSource(forever(_Yield(x)))  #940 (line in Coconut source)


    def __fmap__(  #942 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_O_20], _coconut_typevar_B_11]) -> ZipSource[_coconut_typevar_B_11]:  #943 (line in Coconut source)
        return ZipSource(  #942 (line in Coconut source)
            mapOutput(func, self.getZipSource))  #943 (line in Coconut source)


    def __ap__(self, other: ZipSource[T.Any]) -> ZipSource[T.Any]:  #946 (line in Coconut source)
        return ZipSource(zipSourcesApp(self.getZipSource, other.getZipSource))  #947 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getZipSource',))  #947 (line in Coconut source)

_coconut_typevar_I_21 = _coconut.typing.TypeVar("_coconut_typevar_I_21", infer_variance=True)  #950 (line in Coconut source)
_coconut_typevar_R_29 = _coconut.typing.TypeVar("_coconut_typevar_R_29", infer_variance=True)  #950 (line in Coconut source)
_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #959 (line in Coconut source)
if TYPE_CHECKING:  #950 (line in Coconut source)
    class _coconut_data_fields_ZipSink(_coconut.typing.Tuple['ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_21, _coconut_typevar_R_29]):  #950 (line in Coconut source)
        __match_args__ = ('getZipSink',)  #950 (line in Coconut source)
        def __new__(cls, getZipSink: 'ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]'):  #950 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #950 (line in Coconut source)
        @_coconut.property  #950 (line in Coconut source)
        def getZipSink(self) -> 'ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]':  #950 (line in Coconut source)
            raise _coconut.NotImplementedError()  #950 (line in Coconut source)
else:  #950 (line in Coconut source)
    class _coconut_data_fields_ZipSink(_coconut.typing.NamedTuple("ZipSink", [("getZipSink", 'ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]')]), _coconut.typing.Generic[_coconut_typevar_I_21, _coconut_typevar_R_29]):  #950 (line in Coconut source)
        __slots__ = ()  #950 (line in Coconut source)
class ZipSink(_coconut_data_fields_ZipSink[_coconut_typevar_I_21, _coconut_typevar_R_29], _coconut.typing.Generic[_coconut_typevar_I_21, _coconut_typevar_R_29]):  #950 (line in Coconut source)
    """
    newtype ZipSink i m r = ZipSink {getZipSink :: ConduitT i Void m r}
    -- an Applicative that gives the same input to all of the sinks:
    --  ZipSink(sumC).__fmap__(curry(/)) <*> ZipSink(lengthC) is their average
    """  #955 (line in Coconut source)
    __slots__ = ()  #950 (line in Coconut source)
    _coconut_is_data = True  #950 (line in Coconut source)
    __match_args__ = ('getZipSink',)  #950 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #950 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #950 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #950 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #950 (line in Coconut source)
    def __eq__(self, other):  #950 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #950 (line in Coconut source)
    def __hash__(self):  #950 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #950 (line in Coconut source)
    if not TYPE_CHECKING:  #950 (line in Coconut source)
        getZipSink: ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]  #950 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #950 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #950 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #950 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #950 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #950 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getZipSink,) = _coconut.data_field_getters(1)  #950 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #950 (line in Coconut source)

    @staticmethod  #956 (line in Coconut source)
    def __pure__(x: T.Any) -> ZipSink[T.Any, T.Any]:  #957 (line in Coconut source)
        return ZipSink(_Return(x))  #957 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_R_29], _coconut_typevar_S_7]) -> ZipSink[_coconut_typevar_I_21, _coconut_typevar_S_7]:  #959 (line in Coconut source)
        return ZipSink(  #959 (line in Coconut source)
            self.getZipSink.__fmap__(func))  #960 (line in Coconut source)


    def __ap__(self, other: ZipSink[T.Any, T.Any]) -> ZipSink[T.Any, T.Any]:  #963 (line in Coconut source)
        return ZipSink(zipConduitApp(self.getZipSink, other.getZipSink))  #964 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getZipSink',))  #964 (line in Coconut source)

_coconut_typevar_I_22 = _coconut.typing.TypeVar("_coconut_typevar_I_22", infer_variance=True)  #967 (line in Coconut source)
_coconut_typevar_O_21 = _coconut.typing.TypeVar("_coconut_typevar_O_21", infer_variance=True)  #967 (line in Coconut source)
_coconut_typevar_R_30 = _coconut.typing.TypeVar("_coconut_typevar_R_30", infer_variance=True)  #967 (line in Coconut source)
_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #976 (line in Coconut source)
if TYPE_CHECKING:  #967 (line in Coconut source)
    class _coconut_data_fields_ZipConduit(_coconut.typing.Tuple['ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]):  #967 (line in Coconut source)
        __match_args__ = ('getZipConduit',)  #967 (line in Coconut source)
        def __new__(cls, getZipConduit: 'ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]'):  #967 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #967 (line in Coconut source)
        @_coconut.property  #967 (line in Coconut source)
        def getZipConduit(self) -> 'ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]':  #967 (line in Coconut source)
            raise _coconut.NotImplementedError()  #967 (line in Coconut source)
else:  #967 (line in Coconut source)
    class _coconut_data_fields_ZipConduit(_coconut.typing.NamedTuple("ZipConduit", [("getZipConduit", 'ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]')]), _coconut.typing.Generic[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]):  #967 (line in Coconut source)
        __slots__ = ()  #967 (line in Coconut source)
class ZipConduit(_coconut_data_fields_ZipConduit[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30], _coconut.typing.Generic[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]):  #967 (line in Coconut source)
    """
    newtype ZipConduit i o m r = ZipConduit {getZipConduit :: ConduitT i o m r}
    -- an Applicative that gives the same input to all of the conduits, and
    --  yields what all of them do
    """  #972 (line in Coconut source)
    __slots__ = ()  #967 (line in Coconut source)
    _coconut_is_data = True  #967 (line in Coconut source)
    __match_args__ = ('getZipConduit',)  #967 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #967 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #967 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #967 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #967 (line in Coconut source)
    def __eq__(self, other):  #967 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #967 (line in Coconut source)
    def __hash__(self):  #967 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #967 (line in Coconut source)
    if not TYPE_CHECKING:  #967 (line in Coconut source)
        getZipConduit: ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]  #967 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #967 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #967 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #967 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #967 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #967 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getZipConduit,) = _coconut.data_field_getters(1)  #967 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #967 (line in Coconut source)

    @staticmethod  #973 (line in Coconut source)
    def __pure__(x: T.Any) -> ZipConduit[T.Any, T.Any, T.Any]:  #974 (line in Coconut source)
        return ZipConduit(_Return(x))  #974 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_R_30], _coconut_typevar_S_8]) -> ZipConduit[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_S_8]:  #976 (line in Coconut source)
        return ZipConduit(  #976 (line in Coconut source)
            self.getZipConduit.__fmap__(func))  #977 (line in Coconut source)


    def __ap__(  #980 (line in Coconut source)
        self,  #981 (line in Coconut source)
        other: ZipConduit[T.Any, T.Any, T.Any]  #982 (line in Coconut source)
        ) -> ZipConduit[T.Any, T.Any, T.Any]:  #983 (line in Coconut source)
        return ZipConduit(zipConduitApp(self.getZipConduit, other.getZipConduit))  #984 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getZipConduit',))  #984 (line in Coconut source)

def sequenceSources(sources: T.Any) -> Source[T.Any]:  #987 (line in Coconut source)
    """
    sequenceSources :: (Traversable f, Monad m) => f (ConduitT () o m ()) -> ConduitT () (f o) m ()
    -- lists (or dicts, etc.) of what each source yields, until one of them ends
    """  #991 (line in Coconut source)
    return ((asTypeOf)(traverse(ZipSource, sources), ZipSource(_done))).getZipSource  #992 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceSources)  #987 (line in Coconut source)


def sequenceSinks(sinks: T.Any) -> Sink[T.Any, T.Any]:  #995 (line in Coconut source)
    """
    sequenceSinks :: (Traversable f, Monad m) => f (ConduitT i Void m r) -> ConduitT i Void m (f r)
    -- gives the same input to all of the sinks: sequenceSinks([sumC, lengthC])
    """  #999 (line in Coconut source)
    return ((asTypeOf)(traverse(ZipSink, sinks), ZipSink(_done))).getZipSink  #1000 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceSinks)  #995 (line in Coconut source)


def sequenceConduits(conduits: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #1003 (line in Coconut source)
    """
    sequenceConduits :: (Traversable f, Monad m) => f (ConduitT i o m r) -> ConduitT i o m (f r)
    -- gives the same input to all of the conduits, and yields what all of
    --  them do
    """  #1008 (line in Coconut source)
    return ((asTypeOf)(traverse(ZipConduit, conduits), ZipConduit(_done))).getZipConduit  #1009 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceConduits)  #1003 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1012 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #1012 (line in Coconut source)

@_coconut_tco  #1012 (line in Coconut source)
def mergeSource(source: Source[_coconut_typevar_A_13]) -> Conduit[_coconut_typevar_B_12, (_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_B_12])]:  #1012 (line in Coconut source)
    """
    mergeSource :: Monad m => ConduitT () i m () -> ConduitT a (i, a) m ()
    -- pairs each input with something from source, until either ends:
    --  mergeSource(yieldMany(count())) numbers them
    """  #1017 (line in Coconut source)
    return _coconut_tail_call_of(_await_with)(_coconut_lambda_partial(_maybe_do, lambda x: (bind)(_next_output(source), (lambda output: (  #1018 (line in Coconut source)
        _Leftover(x) if (isinstance)(output, Left)  #1019 (line in Coconut source)
        else _Under(_Yield((output.x[0], x)), _Then(lambda _: mergeSource(output.x[1]))))))))  #1020 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeSource)  #1012 (line in Coconut source)


_coconut_typevar_I_23 = _coconut.typing.TypeVar("_coconut_typevar_I_23", infer_variance=True)  #1024 (line in Coconut source)

@_coconut_tco  #1024 (line in Coconut source)
def passthroughSink(sink: Sink[_coconut_typevar_I_23, T.Any], final: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[_coconut_typevar_I_23, _coconut_typevar_I_23]:  #1024 (line in Coconut source)
    """
    passthroughSink :: Monad m => ConduitT i Void m r -> (r -> m ()) -> ConduitT i i m ()
    -- gives everything that passes through to sink as well, and runs final on
    --  its result
    """  #1029 (line in Coconut source)
    return _coconut_tail_call_of(_pass_through)(final, nothing, (), sink)  #1030 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(passthroughSink)  #1024 (line in Coconut source)


def _pass_through(  #1033 (line in Coconut source)
    final: _coconut.typing.Callable[[T.Any], T.Any],  #1034 (line in Coconut source)
    unsent: Maybe[T.Any],  #1035 (line in Coconut source)
    unused: T.Any,  #1036 (line in Coconut source)
    sink: _C  #1037 (line in Coconut source)
    ) -> _C:  #1038 (line in Coconut source)
# (an input is only yielded once the sink is done with it, so that the
#  sink gets it even if whatever is downstream never asks for another)
    send = _maybe_do(_Yield, unsent)  #1041 (line in Coconut source)

    if TYPE_CHECKING:  #1043 (line in Coconut source)
        @_coconut_tco  #1043 (line in Coconut source)
        def go_on(stepped: Stepped[T.Any, T.Any, T.Any]) -> _C:  #1043 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #1043 (line in Coconut source)
                if _coconut.isinstance(stepped, Finished) or _coconut.isinstance(stepped, PutBack) or _coconut.isinstance(stepped, Awaited) or _coconut.isinstance(stepped, Yielded):  #1043 (line in Coconut source)
                    pass  #1043 (line in Coconut source)
                else:  #1043 (line in Coconut source)
                    _coconut.match_must_be_total(stepped)  #1043 (line in Coconut source)
            if _coconut.isinstance(stepped, Finished):  #1045 (line in Coconut source)
                result = stepped.result  #1045 (line in Coconut source)
                return (bind)(send, (lambda _: (bind)(_Action(final(result)), const(_forward))))  #1045 (line in Coconut source)
            if _coconut.isinstance(stepped, PutBack):  #1046 (line in Coconut source)
                _coconut_case_x_8 = stepped.x  #1046 (line in Coconut source)
                rest = stepped.rest  #1046 (line in Coconut source)
                return _pass_through(final, unsent, (_coconut_case_x_8, unused), rest)  #1046 (line in Coconut source)
            _coconut_case_item_2 = stepped  #1047 (line in Coconut source)
            if _coconut.bool():  #1047 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, Awaited)  #1047 (line in Coconut source)
                _coconut_case_resume_0 = _coconut_case_item_2.resume  #1047 (line in Coconut source)
                if unused:  #1047 (line in Coconut source)
                    return _pass_through(  #1047 (line in Coconut source)
                        final, unsent, unused[1], _coconut_case_resume_0(Just(unused[0])))  #1048 (line in Coconut source)
            if _coconut.isinstance(stepped, Awaited):  #1050 (line in Coconut source)
                _coconut_case_resume_1 = stepped.resume  #1050 (line in Coconut source)
                return (bind)(send, (lambda _: _await_with(lambda x: _pass_through(final, x, (), _coconut_case_resume_1(x)))))  #1050 (line in Coconut source)
            if _coconut.isinstance(stepped, Yielded):  #1051 (line in Coconut source)
                raise TypeError("passthroughSink: the sink yields")  #1052 (line in Coconut source)

            raise _coconut.NotImplementedError  #1043 (line in Coconut source)
    else:  #1043 (line in Coconut source)
        @_coconut_tco  #1043 (line in Coconut source)
        @_coconut_match_params('1 stepped', {"stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": '_C'}, closure={"Stepped": lambda: Stepped, "T": lambda: T, "_C": lambda: _C})  #1044 (line in Coconut source)
        def go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1043 (line in Coconut source)

            _coconut_match_check_15 = False  # type: _coconut.bool  #1043 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1043 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1043 (line in Coconut source)
            if not _coconut_match_check_15:  #1045 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1045 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[0]  #1045 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_66, Finished):  #1045 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is Finished and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, Finished, 'Finished', 1)  #1045 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #1045 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_67[0]  #1045 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1045 (line in Coconut source)
                                _coconut_match_check_15 = True  #1045 (line in Coconut source)
                if _coconut_match_check_15:  #1045 (line in Coconut source)
                    result = _coconut_match_set_name_result  #1045 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(send, (lambda _: (bind)(_Action(final(result)), const(_forward))))  #1045 (line in Coconut source)

            if not _coconut_match_check_15:  #1046 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1046 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #1046 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, PutBack):  #1046 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is PutBack and _coconut.len(_coconut_match_temp_68) == 2 else _coconut_match_data_fields(_coconut_match_temp_68, PutBack, 'PutBack', 2)  #1046 (line in Coconut source)
                        if _coconut_match_temp_69 is not None:  #1046 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_69[0]  #1046 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_69[1]  #1046 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1046 (line in Coconut source)
                                _coconut_match_check_15 = True  #1046 (line in Coconut source)
                if _coconut_match_check_15:  #1046 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1046 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #1046 (line in Coconut source)

                    return _coconut_tail_call_of(_pass_through)(final, unsent, (x, unused), rest)  #1046 (line in Coconut source)

            if not _coconut_match_check_15:  #1047 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1047 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[0]  #1047 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_70, Awaited):  #1047 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is Awaited and _coconut.len(_coconut_match_temp_70) == 1 else _coconut_match_data_fields(_coconut_match_temp_70, Awaited, 'Awaited', 1)  #1047 (line in Coconut source)
                        if _coconut_match_temp_71 is not None:  #1047 (line in Coconut source)
                            _coconut_match_set_name_resume = _coconut_match_temp_71[0]  #1047 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1047 (line in Coconut source)
                                _coconut_match_check_15 = True  #1047 (line in Coconut source)
                if _coconut_match_check_15:  #1047 (line in Coconut source)
                    resume = _coconut_match_set_name_resume  #1047 (line in Coconut source)
                    if unused:  #1047 (line in Coconut source)

                        return _coconut_tail_call_of(_pass_through)(  #1047 (line in Coconut source)
                            final, unsent, unused[1], resume(Just(unused[0])))  #1048 (line in Coconut source)
                    else:  #1047 (line in Coconut source)
                        _coconut_match_check_15 = False  #1047 (line in Coconut source)

            if not _coconut_match_check_15:  #1050 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1050 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[0]  #1050 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_72, Awaited):  #1050 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_temp_72 if _coconut_type(_coconut_match_temp_72) is Awaited and _coconut.len(_coconut_match_temp_72) == 1 else _coconut_match_data_fields(_coconut_match_temp_72, Awaited, 'Awaited', 1)  #1050 (line in Coconut source)
                        if _coconut_match_temp_73 is not None:  #1050 (line in Coconut source)
                            _coconut_match_set_name_resume = _coconut_match_temp_73[0]  #1050 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1050 (line in Coconut source)
                                _coconut_match_check_15 = True  #1050 (line in Coconut source)
                if _coconut_match_check_15:  #1050 (line in Coconut source)
                    resume = _coconut_match_set_name_resume  #1050 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(send, (lambda _: _await_with(lambda x: _pass_through(final, x, (), resume(x)))))  #1050 (line in Coconut source)

            if not _coconut_match_check_15:  #1051 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1051 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[0]  #1051 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_74, Yielded):  #1051 (line in Coconut source)
                        _coconut_match_temp_75 = _coconut_match_temp_74 if _coconut_type(_coconut_match_temp_74) is Yielded and _coconut.len(_coconut_match_temp_74) == 2 else _coconut_match_data_fields(_coconut_match_temp_74, Yielded, 'Yielded', 2)  #1051 (line in Coconut source)
                        if _coconut_match_temp_75 is not None:  #1051 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1051 (line in Coconut source)
                                _coconut_match_check_15 = True  #1051 (line in Coconut source)
                if _coconut_match_check_15:  #1051 (line in Coconut source)

                    raise TypeError("passthroughSink: the sink yields")  #1052 (line in Coconut source)


            if _coconut_match_check_15 is False:  #1043 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on:', _coconut_match_args, _coconut_match_kwargs)  #1043 (line in Coconut source)




    return _Under(step(sink), _Then(go_on))  #1054 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pass_through)  #1033 (line in Coconut source)


@_coconut_tco  #1057 (line in Coconut source)
def sourceToList(source: Source[T.Any]) -> T.Any:  #1057 (line in Coconut source)
    """
    sourceToList :: Monad m => ConduitT () a m () -> m [a]
    """  #1060 (line in Coconut source)
    return _coconut_tail_call_of(runConduit(_collect(source, ())).__fmap__)(lambda xs: list(reversed(_cells(xs))))  #1061 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceToList)  #1057 (line in Coconut source)


@_coconut_tco  #1064 (line in Coconut source)
def _collect(source: _C, collected: T.Any) -> _C:  #1064 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_next_output(source), (lambda output: (  #1065 (line in Coconut source)
        _Return(collected)  #1066 (line in Coconut source)
        if (isinstance)(output, Left)  #1067 (line in Coconut source)
        else _collect(output.x[1], (output.x[0], collected)))))  #1068 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #1064 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1072 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #1081 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Flush: 'Flush[_coconut.typing.Any]'  #1072 (line in Coconut source)
class _coconut_union_Flush(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_14]):  #1072 (line in Coconut source)
    """
    data Flush a = Chunk a | Flush
    -- for streams where something can ask for everything so far to be sent on
    """  #1076 (line in Coconut source)
    __slots__ = ()  #1072 (line in Coconut source)
    if TYPE_CHECKING:  #1072 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Flush[_coconut.typing.Any]], ...]]'  #1072 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Flush[_coconut.typing.Any]]]'  #1072 (line in Coconut source)
    else:  #1072 (line in Coconut source)
        _coconut_union_variants = ('Chunk', 'Flush_')  #1072 (line in Coconut source)

    if TYPE_CHECKING:  #1081 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Chunk[_coconut_typevar_A_14], Flush_[_coconut_typevar_A_14]], func: _coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_B_13]) -> Flush[_coconut_typevar_B_13]:  # pyright: ignore[reportGeneralTypeIssues]  #1081 (line in Coconut source)

            if _coconut.isinstance(self, Chunk):  #1083 (line in Coconut source)
                x = self.x  #1083 (line in Coconut source)
                return Chunk(func(x))  #1083 (line in Coconut source)
            return Flush_()  #1084 (line in Coconut source)

    else:  #1081 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #1081 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1081 (line in Coconut source)

            _coconut_match_check_16 = False  # type: _coconut.bool  #1081 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1081 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #1081 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1081 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1081 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #1081 (line in Coconut source)
            if not _coconut_match_check_16:  #1083 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1083 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #1083 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[0]  #1083 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #1083 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_76, Chunk):  #1083 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is Chunk and _coconut.len(_coconut_match_temp_76) == 1 else _coconut_match_data_fields(_coconut_match_temp_76, Chunk, 'Chunk', 1)  #1083 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_77  #1083 (line in Coconut source)
                        if _coconut_match_temp_78 is not None:  #1083 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_78[0]  #1083 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1083 (line in Coconut source)
                                _coconut_match_check_16 = True  #1083 (line in Coconut source)
                if _coconut_match_check_16:  #1083 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1083 (line in Coconut source)
                    func = _coconut_match_set_name_func  #1083 (line in Coconut source)

                    return Chunk(func(x))  #1083 (line in Coconut source)

            if not _coconut_match_check_16:  #1084 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #1084 (line in Coconut source)
                if _coconut_match_args_len == 2:  #1084 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1084 (line in Coconut source)
                        _coconut_match_check_16 = True  #1084 (line in Coconut source)
                if _coconut_match_check_16:  #1084 (line in Coconut source)

                    return Flush_()  #1084 (line in Coconut source)


            if _coconut_match_check_16 is False:  #1081 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args, _coconut_match_kwargs)  #1081 (line in Coconut source)




    def __show__(self: _coconut.typing.Union[Chunk[_coconut_typevar_A_14], Flush_[_coconut_typevar_A_14]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #1086 (line in Coconut source)
        return ("Flush"  #1087 (line in Coconut source)
            if (isinstance)(self, Flush_)  #1088 (line in Coconut source)
            else f"Chunk {showsPrec(11, self[0])('')}")  #1089 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1072 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Flush'))(_coconut_union_Flush)  #1072 (line in Coconut source)
if TYPE_CHECKING:  #1077 (line in Coconut source)
    class _coconut_data_fields_Chunk(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_14]):  #1077 (line in Coconut source)
        __match_args__ = ('x',)  #1077 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> 'Chunk[_coconut.typing.Any]':  #1077 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1077 (line in Coconut source)
        @_coconut.property  #1077 (line in Coconut source)
        def x(self) -> 'T.Any':  #1077 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1077 (line in Coconut source)
else:  #1077 (line in Coconut source)
    class _coconut_data_fields_Chunk(_coconut.typing.NamedTuple("Chunk", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_14]):  #1077 (line in Coconut source)
        __slots__ = ()  #1077 (line in Coconut source)
class Chunk(_coconut_union_Flush[_coconut_typevar_A_14], _coconut_data_fields_Chunk[_coconut_typevar_A_14], _coconut.union_variant):  #1077 (line in Coconut source)
    __slots__ = ()  #1077 (line in Coconut source)
    _coconut_is_data = True  #1077 (line in Coconut source)
    __match_args__ = ('x',)  #1077 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1077 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1077 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1077 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1077 (line in Coconut source)
    def __eq__(self, other):  #1077 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1077 (line in Coconut source)
    def __hash__(self):  #1077 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1077 (line in Coconut source)
    if not TYPE_CHECKING:  #1077 (line in Coconut source)
        x: T.Any  #1077 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1077 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1077 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1077 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1077 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1077 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #1077 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1077 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #1077 (line in Coconut source)
class Flush_(_coconut_union_Flush[_coconut_typevar_A_14], _coconut.collections.namedtuple("Flush_", ()), _coconut.union_variant):  #1078 (line in Coconut source)
    __slots__ = ()  #1078 (line in Coconut source)
    _coconut_is_data = True  #1078 (line in Coconut source)
    __match_args__ = ()  #1078 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1078 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1078 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1078 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1078 (line in Coconut source)
    def __eq__(self, other):  #1078 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1078 (line in Coconut source)
    def __hash__(self):  #1078 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1078 (line in Coconut source)
    if not TYPE_CHECKING:  #1078 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1078 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1078 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1078 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1078 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1078 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1078 (line in Coconut source)


if TYPE_CHECKING:  #1072 (line in Coconut source)
    Flush = _coconut.typing.Union[Chunk[_coconut_typevar_A_14], Flush_[_coconut_typevar_A_14]]  #1072 (line in Coconut source)
else:  #1072 (line in Coconut source)
    _coconut_union_Flush.__union_variants__ = (Chunk, Flush_)  #1072 (line in Coconut source)
    _coconut_union_Flush.__union__ = _coconut_union_Flush  #1072 (line in Coconut source)
    Flush = _coconut_union_Flush  #1072 (line in Coconut source)

__all__ = [  #1093 (line in Coconut source)
    "ConduitM",  #1094 (line in Coconut source)
    "Source",  #1095 (line in Coconut source)
    "Conduit",  #1096 (line in Coconut source)
    "Sink",  #1097 (line in Coconut source)
    "Producer",  #1098 (line in Coconut source)
    "Consumer",  #1099 (line in Coconut source)
    "lift",  #1100 (line in Coconut source)
    "liftIO",  #1101 (line in Coconut source)
    "Finished",  #1102 (line in Coconut source)
    "Awaited",  #1103 (line in Coconut source)
    "Yielded",  #1104 (line in Coconut source)
    "PutBack",  #1105 (line in Coconut source)
    "Chunk",  #1106 (line in Coconut source)
    "Flush_",  #1107 (line in Coconut source)
    "await_",  #1108 (line in Coconut source)
    "leftover",  #1109 (line in Coconut source)
    "ConduitT",  #1110 (line in Coconut source)
    "Stepped",  #1111 (line in Coconut source)
    "asConduit",  #1112 (line in Coconut source)
    "runConduit",  #1113 (line in Coconut source)
    "runConduitPure",  #1114 (line in Coconut source)
    "runConduitRes",  #1115 (line in Coconut source)
    "step",  #1116 (line in Coconut source)
    "through",  #1117 (line in Coconut source)
    "proceed",  #1118 (line in Coconut source)
    "yield_",  #1119 (line in Coconut source)
    "yieldM",  #1120 (line in Coconut source)
    "awaitForever",  #1121 (line in Coconut source)
    "toProducer",  #1122 (line in Coconut source)
    "toConsumer",  #1123 (line in Coconut source)
    "bracketP",  #1124 (line in Coconut source)
    "fuse",  #1125 (line in Coconut source)
    "connect",  #1126 (line in Coconut source)
    "fuseBothMaybe",  #1127 (line in Coconut source)
    "fuseBoth",  #1128 (line in Coconut source)
    "fuseUpstream",  #1129 (line in Coconut source)
    "fuseReturnLeftovers",  #1130 (line in Coconut source)
    "fuseLeftovers",  #1131 (line in Coconut source)
    "SealedConduitT",  #1132 (line in Coconut source)
    "sealConduitT",  #1133 (line in Coconut source)
    "unsealConduitT",  #1134 (line in Coconut source)
    "connectResumeConduit",  #1135 (line in Coconut source)
    "connectResume",  #1136 (line in Coconut source)
    "unconsM",  #1137 (line in Coconut source)
    "unconsEitherM",  #1138 (line in Coconut source)
    "transPipe",  #1139 (line in Coconut source)
    "mapOutput",  #1140 (line in Coconut source)
    "mapOutputMaybe",  #1141 (line in Coconut source)
    "mapInput",  #1142 (line in Coconut source)
    "mapInputM",  #1143 (line in Coconut source)
    "catchC",  #1144 (line in Coconut source)
    "handleC",  #1145 (line in Coconut source)
    "tryC",  #1146 (line in Coconut source)
    "zipSources",  #1147 (line in Coconut source)
    "zipSourcesApp",  #1148 (line in Coconut source)
    "zipConduitApp",  #1149 (line in Coconut source)
    "zipSinks",  #1150 (line in Coconut source)
    "ZipSource",  #1151 (line in Coconut source)
    "ZipSink",  #1152 (line in Coconut source)
    "ZipConduit",  #1153 (line in Coconut source)
    "sequenceSources",  #1154 (line in Coconut source)
    "sequenceSinks",  #1155 (line in Coconut source)
    "sequenceConduits",  #1156 (line in Coconut source)
    "mergeSource",  #1157 (line in Coconut source)
    "passthroughSink",  #1158 (line in Coconut source)
    "sourceToList",  #1159 (line in Coconut source)
    "Flush", "_coconut_op_U2e_U7c", "_coconut_op_U3d_U24_U3d", "_coconut_op_U24_U3d", "_coconut_op_U3d_U24", "_coconut_op_U24_U24", "_coconut_op_U24_U24_U2b", "_coconut_op_U24_U24_U2b_U2b", "_coconut_op_U3d_U24_U24_U2b_U2b", "_coconut_op_U24_U24_U2b_U2d", "_coconut_op_U24_U3d_U2b", "_coconut_op_U3d_U24_U24_U2b", "_coconut_op_U3d_U24_U24_U2b_U2d"]  #1160 (line in Coconut source)
