#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdcd8b9a5

# Compiled with Coconut version 3.4.0-post_dev35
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #96 (line in Coconut source)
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
        return _Under(self, _Then(_coconut_base_compose(func, (_Return, 0, False))))  #85 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], ConduitT[T.Any, T.Any, _coconut_typevar_S_1]]) -> ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_S_1]:  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
        return _Under(self, _Then(func))  #87 (line in Coconut source)


    def __mappend__(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]], other: ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_S_2]) -> ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_S_2]:  # pyright: ignore[reportGeneralTypeIssues]  #89 (line in Coconut source)
        return _Under(self, _Then(const(other)))  #89 (line in Coconut source)


    @staticmethod  #91 (line in Coconut source)
    def __mempty__() -> ConduitT[T.Any, T.Any, Unit]:  #92 (line in Coconut source)
        return _Return(())  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __hoist__(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]], nat: _coconut.typing.Callable[[T.Any], T.Any]) -> ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
        return _coconut_tail_call_of(transPipe)(nat, self)  #94 (line in Coconut source)


    def after(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]], source: ConduitT[_coconut_typevar_X_0, _coconut_typevar_I_0, _coconut_typevar_S_3]) -> ConduitT[_coconut_typevar_X_0, _coconut_typevar_O_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #96 (line in Coconut source)
        """p.after(source) = source .| p"""  #97 (line in Coconut source)
        return _Under(self, _Fused(source, (), nothing, None))  #98 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)
        return "<ConduitT>"  #100 (line in Coconut source)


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

class _coconut_union__Frame(_coconut.union_base):  #109 (line in Coconut source)
    """What to do with the result, awaits, yields, or leftovers of a conduit."""  #110 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    if TYPE_CHECKING:  #109 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Then], _coconut.typing.Type[_Fused], _coconut.typing.Type[_Waiting], _coconut.typing.Type[_For], _coconut.typing.Type[_Feed], _coconut.typing.Type[_Step]], ...]]'  #109 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #109 (line in Coconut source)
    else:  #109 (line in Coconut source)
        _coconut_union_variants = ('_Then', '_Fused', '_Waiting', '_For', '_Feed', '_Step')  #109 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #109 (line in Coconut source)
class _Then(_coconut_union__Frame, _coconut.typing.NamedTuple("_Then", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('func',)  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #111 (line in Coconut source)

# around what's downstream, with what's upstream (which has ended if ended is
#  Just its result), a linked list of the inputs that were put back, and
#  what to do with all of that at the end if it isn't None
class _Fused(_coconut_union__Frame, _coconut.typing.NamedTuple("_Fused", [("source", 'T.Any'), ("leftovers", 'T.Any'), ("ended", 'Maybe[T.Any]'), ("finish", 'T.Any')]), _coconut.union_variant):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('source', 'leftovers', 'ended', 'finish')  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        source: T.Any  #116 (line in Coconut source)
        leftovers: T.Any  #116 (line in Coconut source)
        ended: Maybe[T.Any]  #116 (line in Coconut source)
        finish: T.Any  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source, leftovers, ended, finish,) = _coconut.data_field_getters(4)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source', 'leftovers', 'ended', 'finish'))  #116 (line in Coconut source)
# around what's upstream, with the frames of the await that's waiting for it
class _Waiting(_coconut_union__Frame, _coconut.typing.NamedTuple("_Waiting", [("captured", 'T.Any'), ("finish", 'T.Any')]), _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('captured', 'finish')  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        captured: T.Any  #118 (line in Coconut source)
        finish: T.Any  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captured, finish,) = _coconut.data_field_getters(2)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captured', 'finish'))  #118 (line in Coconut source)

# replaces yields, or awaits and leftovers
class _For(_coconut_union__Frame, _coconut.typing.NamedTuple("_For", [("body", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('body',)  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        body: _coconut.typing.Callable[[T.Any], T.Any]  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #121 (line in Coconut source)
class _Feed(_coconut_union__Frame, _coconut.typing.NamedTuple("_Feed", [("source", 'T.Any'), ("back", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('source', 'back')  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        source: T.Any  #122 (line in Coconut source)
        back: _coconut.typing.Callable[[T.Any], T.Any]  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source, back,) = _coconut.data_field_getters(2)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source', 'back'))  #122 (line in Coconut source)

# stops at whatever happens first
class _Step(_coconut_union__Frame, _coconut.collections.namedtuple("_Step", ()), _coconut.union_variant):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ()  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)



if TYPE_CHECKING:  #109 (line in Coconut source)
    _Frame = _Then | _Fused | _Waiting | _For | _Feed | _Step  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_Then, _Fused, _Waiting, _For, _Feed, _Step)  #109 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #109 (line in Coconut source)
    _Frame = _coconut_union__Frame  #109 (line in Coconut source)

_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #128 (line in Coconut source)
class _coconut_union_Stepped(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #128 (line in Coconut source)
    """
    How far a conduit got before it did something (what step returns): it
    finished with a result, awaited, yielded x, or put x back; the last three
    come with how to go on from there.
    """  #133 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    if TYPE_CHECKING:  #128 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Stepped[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #128 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Stepped[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #128 (line in Coconut source)
    else:  #128 (line in Coconut source)
        _coconut_union_variants = ('Finished', 'Awaited', 'Yielded', 'PutBack')  #128 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Stepped'))(_coconut_union_Stepped)  #128 (line in Coconut source)
if TYPE_CHECKING:  #134 (line in Coconut source)
    class _coconut_data_fields_Finished(_coconut.typing.Tuple['_coconut_typevar_R_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #134 (line in Coconut source)
        __match_args__ = ('result',)  #134 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_R_1') -> 'Finished[_coconut.typing.Any, _coconut.typing.Any, _coconut_typevar_R_1]':  #134 (line in Coconut source)
            raise _coconut.NotImplementedError()  #134 (line in Coconut source)
        @_coconut.property  #134 (line in Coconut source)
        def result(self) -> '_coconut_typevar_R_1':  #134 (line in Coconut source)
            raise _coconut.NotImplementedError()  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    class _coconut_data_fields_Finished(_coconut.typing.NamedTuple("Finished", [("result", '_coconut_typevar_R_1')]), _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #134 (line in Coconut source)
        __slots__ = ()  #134 (line in Coconut source)
class Finished(_coconut_union_Stepped[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut_data_fields_Finished[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.union_variant):  #134 (line in Coconut source)
    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('result',)  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        result: _coconut_typevar_R_1  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #134 (line in Coconut source)
if TYPE_CHECKING:  #135 (line in Coconut source)
    class _coconut_data_fields_Awaited(_coconut.typing.Tuple['_coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #135 (line in Coconut source)
        __match_args__ = ('resume',)  #135 (line in Coconut source)
        def __new__(cls, resume: '_coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]'):  #135 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #135 (line in Coconut source)
        @_coconut.property  #135 (line in Coconut source)
        def resume(self) -> '_coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]':  #135 (line in Coconut source)
            raise _coconut.NotImplementedError()  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    class _coconut_data_fields_Awaited(_coconut.typing.NamedTuple("Awaited", [("resume", '_coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]')]), _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #135 (line in Coconut source)
        __slots__ = ()  #135 (line in Coconut source)
class Awaited(_coconut_union_Stepped[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut_data_fields_Awaited[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.union_variant):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('resume',)  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        resume: _coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resume,) = _coconut.data_field_getters(1)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resume',))  #135 (line in Coconut source)
if TYPE_CHECKING:  #136 (line in Coconut source)
    class _coconut_data_fields_Yielded(_coconut.typing.Tuple['_coconut_typevar_O_1', 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #136 (line in Coconut source)
        __match_args__ = ('x', 'rest')  #136 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_O_1', rest: 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]'):  #136 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #136 (line in Coconut source)
        @_coconut.property  #136 (line in Coconut source)
        def x(self) -> '_coconut_typevar_O_1':  #136 (line in Coconut source)
            raise _coconut.NotImplementedError()  #136 (line in Coconut source)
        @_coconut.property  #136 (line in Coconut source)
        def rest(self) -> 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]':  #136 (line in Coconut source)
            raise _coconut.NotImplementedError()  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    class _coconut_data_fields_Yielded(_coconut.typing.NamedTuple("Yielded", [("x", '_coconut_typevar_O_1'), ("rest", 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]')]), _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #136 (line in Coconut source)
        __slots__ = ()  #136 (line in Coconut source)
class Yielded(_coconut_union_Stepped[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut_data_fields_Yielded[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.union_variant):  #136 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ('x', 'rest')  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        x: _coconut_typevar_O_1  #136 (line in Coconut source)
        rest: ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, rest,) = _coconut.data_field_getters(2)  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'rest'))  #136 (line in Coconut source)
if TYPE_CHECKING:  #137 (line in Coconut source)
    class _coconut_data_fields_PutBack(_coconut.typing.Tuple['_coconut_typevar_I_1', 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #137 (line in Coconut source)
        __match_args__ = ('x', 'rest')  #137 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_I_1', rest: 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]'):  #137 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #137 (line in Coconut source)
        @_coconut.property  #137 (line in Coconut source)
        def x(self) -> '_coconut_typevar_I_1':  #137 (line in Coconut source)
            raise _coconut.NotImplementedError()  #137 (line in Coconut source)
        @_coconut.property  #137 (line in Coconut source)
        def rest(self) -> 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]':  #137 (line in Coconut source)
            raise _coconut.NotImplementedError()  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    class _coconut_data_fields_PutBack(_coconut.typing.NamedTuple("PutBack", [("x", '_coconut_typevar_I_1'), ("rest", 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]')]), _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #137 (line in Coconut source)
        __slots__ = ()  #137 (line in Coconut source)
class PutBack(_coconut_union_Stepped[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut_data_fields_PutBack[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.union_variant):  #137 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('x', 'rest')  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        x: _coconut_typevar_I_1  #137 (line in Coconut source)
        rest: ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, rest,) = _coconut.data_field_getters(2)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'rest'))  #137 (line in Coconut source)


if TYPE_CHECKING:  #128 (line in Coconut source)
    Stepped = _coconut.typing.Union[Finished[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], Awaited[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], Yielded[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], PutBack[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    _coconut_union_Stepped.__union_variants__ = (Finished, Awaited, Yielded, PutBack)  #128 (line in Coconut source)
    _coconut_union_Stepped.__union__ = _coconut_union_Stepped  #128 (line in Coconut source)
    Stepped = _coconut_union_Stepped  #128 (line in Coconut source)

_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #140 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #140 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #140 (line in Coconut source)
if TYPE_CHECKING:  #140 (line in Coconut source)
    ConduitM = _coconut.TypeAliasType("ConduitM", 'ConduitT[_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_R_2]', type_params=(_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_R_2,))  # type: _coconut.typing.TypeAlias  #140 (line in Coconut source)
else:  #140 (line in Coconut source)
    ConduitM = _coconut_type_alias('ConduitM', 'ConduitT[_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_R_2]', _coconut.globals(), None, None, (_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_R_2,))  #140 (line in Coconut source)

#: type Source m o = ConduitT () o m (): yields Os
_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #142 (line in Coconut source)
if TYPE_CHECKING:  #142 (line in Coconut source)
    Source = _coconut.TypeAliasType("Source", 'ConduitT[T.Any, _coconut_typevar_O_3, Unit]', type_params=(_coconut_typevar_O_3,))  # type: _coconut.typing.TypeAlias  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    Source = _coconut_type_alias('Source', 'ConduitT[T.Any, _coconut_typevar_O_3, Unit]', _coconut.globals(), None, None, (_coconut_typevar_O_3,))  #142 (line in Coconut source)

#: type Conduit i m o = ConduitT i o m (): awaits Is and yields Os
_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #144 (line in Coconut source)
if TYPE_CHECKING:  #144 (line in Coconut source)
    Conduit = _coconut.TypeAliasType("Conduit", 'ConduitT[_coconut_typevar_I_3, _coconut_typevar_O_4, Unit]', type_params=(_coconut_typevar_I_3, _coconut_typevar_O_4,))  # type: _coconut.typing.TypeAlias  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    Conduit = _coconut_type_alias('Conduit', 'ConduitT[_coconut_typevar_I_3, _coconut_typevar_O_4, Unit]', _coconut.globals(), None, None, (_coconut_typevar_I_3, _coconut_typevar_O_4,))  #144 (line in Coconut source)

#: type Sink i m r = ConduitT i Void m r: awaits Is and returns an R
_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", infer_variance=True)  #146 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #146 (line in Coconut source)
if TYPE_CHECKING:  #146 (line in Coconut source)
    Sink = _coconut.TypeAliasType("Sink", 'ConduitT[_coconut_typevar_I_4, T.Any, _coconut_typevar_R_3]', type_params=(_coconut_typevar_I_4, _coconut_typevar_R_3,))  # type: _coconut.typing.TypeAlias  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    Sink = _coconut_type_alias('Sink', 'ConduitT[_coconut_typevar_I_4, T.Any, _coconut_typevar_R_3]', _coconut.globals(), None, None, (_coconut_typevar_I_4, _coconut_typevar_R_3,))  #146 (line in Coconut source)

#: type Producer m o = forall i. ConduitT i o m ()
_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #148 (line in Coconut source)
if TYPE_CHECKING:  #148 (line in Coconut source)
    Producer = _coconut.TypeAliasType("Producer", 'ConduitT[T.Any, _coconut_typevar_O_5, Unit]', type_params=(_coconut_typevar_O_5,))  # type: _coconut.typing.TypeAlias  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    Producer = _coconut_type_alias('Producer', 'ConduitT[T.Any, _coconut_typevar_O_5, Unit]', _coconut.globals(), None, None, (_coconut_typevar_O_5,))  #148 (line in Coconut source)

#: type Consumer i m r = forall o. ConduitT i o m r
_coconut_typevar_I_5 = _coconut.typing.TypeVar("_coconut_typevar_I_5", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #150 (line in Coconut source)
if TYPE_CHECKING:  #150 (line in Coconut source)
    Consumer = _coconut.TypeAliasType("Consumer", 'ConduitT[_coconut_typevar_I_5, T.Any, _coconut_typevar_R_4]', type_params=(_coconut_typevar_I_5, _coconut_typevar_R_4,))  # type: _coconut.typing.TypeAlias  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    Consumer = _coconut_type_alias('Consumer', 'ConduitT[_coconut_typevar_I_5, T.Any, _coconut_typevar_R_4]', _coconut.globals(), None, None, (_coconut_typevar_I_5, _coconut_typevar_R_4,))  #150 (line in Coconut source)


if TYPE_CHECKING:  #152 (line in Coconut source)
    _C = _coconut.TypeAliasType("_C", 'ConduitT[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    _C = _coconut_type_alias('_C', 'ConduitT[T.Any, T.Any, T.Any]', _coconut.globals())  #152 (line in Coconut source)



@_coconut_tco  #155 (line in Coconut source)
def asConduit(p: T.Any) -> _C:  #155 (line in Coconut source)
    """
    asConduit :: ConduitT i o m r -> ConduitT i o m r
    -- resolves placeholders like pure(x) and lift(m) to ConduitT
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _done)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asConduit)  #155 (line in Coconut source)


_done: ConduitT[T.Any, T.Any, Unit] = _Return(())  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _run(p: _C, frames: T.Any) -> T.Any:  #166 (line in Coconut source)
    """Run p in the given frames, as an action of the inner monad."""  #167 (line in Coconut source)
    while True:  #166 (line in Coconut source)
        _coconut_case_match_to_0 = p  #167 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #169 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #169 (line in Coconut source)
            x = _coconut_sentinel  #169 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Return):  #169 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Return, '_Return', 1)  #169 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #169 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #169 (line in Coconut source)
                _coconut_case_match_check_0 = True  #169 (line in Coconut source)
        if _coconut_case_match_check_0:  #169 (line in Coconut source)
            x = _coconut_match_set_name_x  #169 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #169 (line in Coconut source)
            return _coconut_tail_call_of(_return)(x, frames)  #170 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #171 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_frame = _coconut_sentinel  #171 (line in Coconut source)
                inner = _coconut_sentinel  #171 (line in Coconut source)
                frame = _coconut_sentinel  #171 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Under):  #171 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Under, '_Under', 2)  #171 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #171 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_1[0]  #171 (line in Coconut source)
                    _coconut_match_set_name_frame = _coconut_match_temp_1[1]  #171 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #171 (line in Coconut source)
            if _coconut_case_match_check_0:  #171 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #171 (line in Coconut source)
                frame = _coconut_match_set_name_frame  #171 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #171 (line in Coconut source)
                try:  #172 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #172 (line in Coconut source)
                except _coconut.NameError:  #172 (line in Coconut source)
                    _coconut_tre_check_0 = False  #172 (line in Coconut source)
                if _coconut_tre_check_0:  #172 (line in Coconut source)
                    (p, frames,) = (asConduit(inner), (frame, frames),)  #172 (line in Coconut source)
                    continue  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asConduit(inner), (frame, frames))  #172 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #173 (line in Coconut source)
            if TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #173 (line in Coconut source)
                _coconut_match_set_name_captured = _coconut_sentinel  #173 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #173 (line in Coconut source)
                captured = _coconut_sentinel  #173 (line in Coconut source)
                value = _coconut_sentinel  #173 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Resume):  #173 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Resume, '_Resume', 2)  #173 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #173 (line in Coconut source)
                    _coconut_match_set_name_captured = _coconut_match_temp_2[0]  #173 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_2[1]  #173 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #173 (line in Coconut source)
            if _coconut_case_match_check_0:  #173 (line in Coconut source)
                captured = _coconut_match_set_name_captured  #173 (line in Coconut source)
                value = _coconut_match_set_name_value  #173 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #173 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(value, captured, frames)  #174 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #175 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Await):  #175 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Await, '_Await', 0)  #175 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #175 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #175 (line in Coconut source)
                return _coconut_tail_call_of(_await)(frames, ())  #176 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #177 (line in Coconut source)
                _coconut_match_set_name_output = _coconut_sentinel  #177 (line in Coconut source)
                output = _coconut_sentinel  #177 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Yield):  #177 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Yield, '_Yield', 1)  #177 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #177 (line in Coconut source)
                    _coconut_match_set_name_output = _coconut_match_temp_4[0]  #177 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #177 (line in Coconut source)
            if _coconut_case_match_check_0:  #177 (line in Coconut source)
                output = _coconut_match_set_name_output  #177 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #177 (line in Coconut source)
                return _coconut_tail_call_of(_yield)(output, frames, ())  #178 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #179 (line in Coconut source)
            if TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #179 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #179 (line in Coconut source)
                result = _coconut_sentinel  #179 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Action):  #179 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Action, '_Action', 1)  #179 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #179 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5[0]  #179 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Pure):  #179 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #179 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_7[0]  #179 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #179 (line in Coconut source)
            if _coconut_case_match_check_0:  #179 (line in Coconut source)
                result = _coconut_match_set_name_result  #179 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #179 (line in Coconut source)
                return _coconut_tail_call_of(_return)(result, frames)  #180 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #181 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #181 (line in Coconut source)
                m = _coconut_sentinel  #181 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Action):  #181 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Action, '_Action', 1)  #181 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #181 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_8[0]  #181 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #181 (line in Coconut source)
            if _coconut_case_match_check_0:  #181 (line in Coconut source)
                m = _coconut_match_set_name_m  #181 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #181 (line in Coconut source)
                return _coconut_tail_call_of((bind))(m, (lambda y: _return(y, frames)))  #182 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #183 (line in Coconut source)
                _coconut_match_set_name_unused = _coconut_sentinel  #183 (line in Coconut source)
                unused = _coconut_sentinel  #183 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Leftover):  #183 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_0, _Leftover, '_Leftover', 1)  #183 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #183 (line in Coconut source)
                    _coconut_match_set_name_unused = _coconut_match_temp_9[0]  #183 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #183 (line in Coconut source)
            if _coconut_case_match_check_0:  #183 (line in Coconut source)
                unused = _coconut_match_set_name_unused  #183 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #183 (line in Coconut source)
                return _coconut_tail_call_of(_put_back)(unused, frames, ())  #184 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                try: assert not _coconut.isinstance(p, (_Return, _Under, _Resume, _Await, _Yield, _Action, _Leftover))  #185 (line in Coconut source)
                finally: pass  #185 (line in Coconut source)
            raise TypeError(f"not a conduit (use lift(m) for an action of the inner monad): {p!r}")  #186 (line in Coconut source)
        return None  #166 (line in Coconut source)

_coconut_recursive_func_0 = _run  #166 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #166 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _return(x: T.Any, frames: T.Any) -> T.Any:  #189 (line in Coconut source)
    """Run the frames after the conduit inside them has returned x."""  #190 (line in Coconut source)
    while True:  #189 (line in Coconut source)
        if not frames:  #191 (line in Coconut source)
            return _coconut_tail_call_of(pure)(x)  #192 (line in Coconut source)
        frame, rest = frames  #193 (line in Coconut source)
        _coconut_case_match_to_1 = frame  #194 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #195 (line in Coconut source)
        if TYPE_CHECKING:  #195 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #195 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #195 (line in Coconut source)
            func = _coconut_sentinel  #195 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Then):  #195 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Then and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Then, '_Then', 1)  #195 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #195 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10[0]  #195 (line in Coconut source)
                _coconut_case_match_check_1 = True  #195 (line in Coconut source)
        if _coconut_case_match_check_1:  #195 (line in Coconut source)
            func = _coconut_match_set_name_func  #195 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #195 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asConduit(func(x)), rest)  #196 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #197 (line in Coconut source)
            if TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #197 (line in Coconut source)
                _coconut_match_set_name_captured = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #197 (line in Coconut source)
                captured = _coconut_sentinel  #197 (line in Coconut source)
                finish = _coconut_sentinel  #197 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Waiting):  #197 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Waiting and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Waiting, '_Waiting', 2)  #197 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #197 (line in Coconut source)
                    _coconut_match_set_name_captured = _coconut_match_temp_11[0]  #197 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_11[1]  #197 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #197 (line in Coconut source)
            if _coconut_case_match_check_1:  #197 (line in Coconut source)
                captured = _coconut_match_set_name_captured  #197 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #197 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #197 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(nothing, captured, (_Fused(None, (), Just(x), finish), rest))  #198 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #199 (line in Coconut source)
            if TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #199 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_leftovers = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_ended = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_at_end = _coconut_sentinel  #199 (line in Coconut source)
                source = _coconut_sentinel  #199 (line in Coconut source)
                leftovers = _coconut_sentinel  #199 (line in Coconut source)
                ended = _coconut_sentinel  #199 (line in Coconut source)
                at_end = _coconut_sentinel  #199 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Fused):  #199 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Fused and _coconut.len(_coconut_case_match_to_1) == 4 else _coconut_match_data_fields(_coconut_case_match_to_1, _Fused, '_Fused', 4)  #199 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #199 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_12[0]  #199 (line in Coconut source)
                    _coconut_match_set_name_leftovers = _coconut_match_temp_12[1]  #199 (line in Coconut source)
                    _coconut_match_set_name_ended = _coconut_match_temp_12[2]  #199 (line in Coconut source)
                    _coconut_match_set_name_at_end = _coconut_match_temp_12[3]  #199 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #199 (line in Coconut source)
            if _coconut_case_match_check_1:  #199 (line in Coconut source)
                source = _coconut_match_set_name_source  #199 (line in Coconut source)
                leftovers = _coconut_match_set_name_leftovers  #199 (line in Coconut source)
                ended = _coconut_match_set_name_ended  #199 (line in Coconut source)
                at_end = _coconut_match_set_name_at_end  #199 (line in Coconut source)
            if _coconut_case_match_check_1 and not (at_end is not None):  #199 (line in Coconut source)
                _coconut_case_match_check_1 = False  #199 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #199 (line in Coconut source)
                if TYPE_CHECKING:  #199 (line in Coconut source)
                    assert at_end is not None  #199 (line in Coconut source)
                return _coconut_tail_call_of(_run)(at_end(x, source, leftovers, ended), rest)  #200 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #201 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Step):  #201 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Step and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _Step, '_Step', 0)  #201 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #201 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #201 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #201 (line in Coconut source)
                try:  #202 (line in Coconut source)
                    _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #202 (line in Coconut source)
                except _coconut.NameError:  #202 (line in Coconut source)
                    _coconut_tre_check_0 = False  #202 (line in Coconut source)
                if _coconut_tre_check_0:  #202 (line in Coconut source)
                    (x, frames,) = (Finished(x), rest,)  #202 (line in Coconut source)
                    continue  #202 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    return _coconut_tail_call_of(_return)(Finished(x), rest)  #202 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #203 (line in Coconut source)
            try:  #204 (line in Coconut source)
                _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #204 (line in Coconut source)
            except _coconut.NameError:  #204 (line in Coconut source)
                _coconut_tre_check_0 = False  #204 (line in Coconut source)
            if _coconut_tre_check_0:  #204 (line in Coconut source)
                (x, frames,) = (x, rest,)  #204 (line in Coconut source)
                continue  #204 (line in Coconut source)
            else:  #204 (line in Coconut source)
                return _coconut_tail_call_of(_return)(x, rest)  #204 (line in Coconut source)

        return None  #189 (line in Coconut source)

_coconut_recursive_func_1 = _return  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_return)  #189 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _reinstate(x: T.Any, captured: T.Any, frames: T.Any) -> T.Any:  #207 (line in Coconut source)
    """Return x to the captured frames (outermost first), put back around frames."""  #208 (line in Coconut source)
    while True:  #207 (line in Coconut source)
        if not captured:  #209 (line in Coconut source)
            return _coconut_tail_call_of(_return)(x, frames)  #210 (line in Coconut source)
        frame, rest = captured  #211 (line in Coconut source)
        try:  #212 (line in Coconut source)
            _coconut_tre_check_0 = _reinstate is _coconut_recursive_func_2  #212 (line in Coconut source)
        except _coconut.NameError:  #212 (line in Coconut source)
            _coconut_tre_check_0 = False  #212 (line in Coconut source)
        if _coconut_tre_check_0:  #212 (line in Coconut source)
            (x, captured, frames,) = (x, rest, (frame, frames),)  #212 (line in Coconut source)
            continue  #212 (line in Coconut source)
        else:  #212 (line in Coconut source)
            return _coconut_tail_call_of(_reinstate)(x, rest, (frame, frames))  #212 (line in Coconut source)
        return None  #207 (line in Coconut source)







_coconut_recursive_func_2 = _reinstate  #207 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reinstate)  #207 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _await(frames: T.Any, captured: T.Any) -> T.Any:  #220 (line in Coconut source)
    while True:  #220 (line in Coconut source)
        if not frames:  #221 (line in Coconut source)
            return _coconut_tail_call_of(_reinstate)(nothing, captured, ())  #222 (line in Coconut source)
        frame, rest = frames  #223 (line in Coconut source)
        _coconut_case_match_to_2 = frame  #224 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #225 (line in Coconut source)
        if TYPE_CHECKING:  #225 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #225 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Then):  #225 (line in Coconut source)
            _coconut_case_match_check_2 = True  #225 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                try: assert _coconut.isinstance(frame, _Then)  #225 (line in Coconut source)
                finally: pass  #225 (line in Coconut source)
            try:  #226 (line in Coconut source)
                _coconut_tre_check_0 = _await is _coconut_recursive_func_3  #226 (line in Coconut source)
            except _coconut.NameError:  #226 (line in Coconut source)
                _coconut_tre_check_0 = False  #226 (line in Coconut source)
            if _coconut_tre_check_0:  #226 (line in Coconut source)
                (frames, captured,) = (rest, (frame, captured),)  #226 (line in Coconut source)
                continue  #226 (line in Coconut source)
            else:  #226 (line in Coconut source)
                return _coconut_tail_call_of(_await)(rest, (frame, captured))  #226 (line in Coconut source)


        if _coconut_case_match_check_2 is False:  #228 (line in Coconut source)
            if TYPE_CHECKING:  #228 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #228 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #228 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #228 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #228 (line in Coconut source)
                _coconut_match_set_name_ended = _coconut_sentinel  #228 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #228 (line in Coconut source)
                source = _coconut_sentinel  #228 (line in Coconut source)
                x = _coconut_sentinel  #228 (line in Coconut source)
                xs = _coconut_sentinel  #228 (line in Coconut source)
                ended = _coconut_sentinel  #228 (line in Coconut source)
                finish = _coconut_sentinel  #228 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Fused):  #228 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Fused and _coconut.len(_coconut_case_match_to_2) == 4 else _coconut_match_data_fields(_coconut_case_match_to_2, _Fused, '_Fused', 4)  #228 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #228 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_14[0]  #228 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14[1]  #228 (line in Coconut source)
                    _coconut_match_set_name_ended = _coconut_match_temp_14[2]  #228 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_14[3]  #228 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #228 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #228 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_15[1]  #228 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #228 (line in Coconut source)
            if _coconut_case_match_check_2:  #228 (line in Coconut source)
                source = _coconut_match_set_name_source  #228 (line in Coconut source)
                x = _coconut_match_set_name_x  #228 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #228 (line in Coconut source)
                ended = _coconut_match_set_name_ended  #228 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #228 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #228 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case _Fused(source, (x, xs), ended, finish):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #228 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #228 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(Just(x), captured, (_Fused(source, xs, ended, finish), rest))  #229 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #230 (line in Coconut source)
            if not TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_2, _Fused)  #230 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #230 (line in Coconut source)
                if TYPE_CHECKING:  #230 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #230 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_sentinel  #230 (line in Coconut source)
                    _coconut_match_set_name_at_end = _coconut_sentinel  #230 (line in Coconut source)
                    source = _coconut_sentinel  #230 (line in Coconut source)
                    at_end = _coconut_sentinel  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _Fused):  #230 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Fused and _coconut.len(_coconut_case_match_to_2) == 4 else _coconut_match_data_fields(_coconut_case_match_to_2, _Fused, '_Fused', 4)  #230 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #230 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_16[0]  #230 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[2]  #230 (line in Coconut source)
                        _coconut_match_set_name_at_end = _coconut_match_temp_16[3]  #230 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_17, Nothing):  #230 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #230 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #230 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #230 (line in Coconut source)
                if _coconut_case_match_check_2:  #230 (line in Coconut source)
                    source = _coconut_match_set_name_source  #230 (line in Coconut source)
                    at_end = _coconut_match_set_name_at_end  #230 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #230 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asConduit(source), (_Waiting(captured, at_end), rest))  #231 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #233 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #233 (line in Coconut source)
                if TYPE_CHECKING:  #233 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _Fused):  #233 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #233 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #233 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(nothing, captured, frames)  #234 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #236 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_Then, _Fused))  #236 (line in Coconut source)
                finally: pass  #236 (line in Coconut source)
                _coconut_match_set_name_feed = _coconut_sentinel  #236 (line in Coconut source)
                feed = _coconut_sentinel  #236 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Feed):  #236 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Feed and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Feed, '_Feed', 2)  #236 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #236 (line in Coconut source)
                    _coconut_match_set_name_feed = _coconut_match_temp_19[0]  #236 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #236 (line in Coconut source)
            if _coconut_case_match_check_2:  #236 (line in Coconut source)
                feed = _coconut_match_set_name_feed  #236 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #236 (line in Coconut source)
                if TYPE_CHECKING:  #236 (line in Coconut source)
                    try: assert _coconut.isinstance(frame, _Feed)  #236 (line in Coconut source)
                    finally: pass  #236 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asConduit(feed), (_Then(lambda y: _Under(_Resume(captured, y), frame)), rest))  #237 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #239 (line in Coconut source)
            if TYPE_CHECKING:  #239 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #239 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Step):  #239 (line in Coconut source)
                _coconut_case_match_check_2 = True  #239 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #239 (line in Coconut source)
                return _coconut_tail_call_of(_return)(Awaited(_coconut_partial(_Resume, captured)), rest)  #240 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #242 (line in Coconut source)
            if TYPE_CHECKING:  #242 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_Feed, _Step))  #242 (line in Coconut source)
                finally: pass  #242 (line in Coconut source)
            return _coconut_tail_call_of(_await)(rest, (frame, captured))  #243 (line in Coconut source)
        return None  #220 (line in Coconut source)

_coconut_recursive_func_3 = _await  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_await)  #220 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _yield(x: T.Any, frames: T.Any, captured: T.Any) -> T.Any:  #246 (line in Coconut source)
    while True:  #246 (line in Coconut source)
        if not frames:  #247 (line in Coconut source)
            raise TypeError("runConduit: the conduit still yields (consume it all with sinkNull or another sink)")  #248 (line in Coconut source)
        frame, rest = frames  #249 (line in Coconut source)
        _coconut_case_match_to_3 = frame  #250 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #251 (line in Coconut source)
        if TYPE_CHECKING:  #251 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #251 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Then):  #251 (line in Coconut source)
            _coconut_case_match_check_3 = True  #251 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                try: assert _coconut.isinstance(frame, _Then)  #251 (line in Coconut source)
                finally: pass  #251 (line in Coconut source)
            try:  #252 (line in Coconut source)
                _coconut_tre_check_0 = _yield is _coconut_recursive_func_4  #252 (line in Coconut source)
            except _coconut.NameError:  #252 (line in Coconut source)
                _coconut_tre_check_0 = False  #252 (line in Coconut source)
            if _coconut_tre_check_0:  #252 (line in Coconut source)
                (x, frames, captured,) = (x, rest, (frame, captured),)  #252 (line in Coconut source)
                continue  #252 (line in Coconut source)
            else:  #252 (line in Coconut source)
                return _coconut_tail_call_of(_yield)(x, rest, (frame, captured))  #252 (line in Coconut source)


        if _coconut_case_match_check_3 is False:  #254 (line in Coconut source)
            if TYPE_CHECKING:  #254 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #254 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #254 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #254 (line in Coconut source)
                waiting = _coconut_sentinel  #254 (line in Coconut source)
                finish = _coconut_sentinel  #254 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Waiting):  #254 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Waiting and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Waiting, '_Waiting', 2)  #254 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #254 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_20[0]  #254 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_20[1]  #254 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #254 (line in Coconut source)
            if _coconut_case_match_check_3:  #254 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #254 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #254 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #254 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(Just(x), waiting, (_Fused(_Resume(captured, ()), (), nothing, finish), rest))  #255 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #256 (line in Coconut source)
            if TYPE_CHECKING:  #256 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #256 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_Then, _Waiting))  #256 (line in Coconut source)
                finally: pass  #256 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #256 (line in Coconut source)
                body = _coconut_sentinel  #256 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _For):  #256 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _For and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _For, '_For', 1)  #256 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #256 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_21[0]  #256 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #256 (line in Coconut source)
            if _coconut_case_match_check_3:  #256 (line in Coconut source)
                body = _coconut_match_set_name_body  #256 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #256 (line in Coconut source)
                if TYPE_CHECKING:  #256 (line in Coconut source)
                    try: assert _coconut.isinstance(frame, _For)  #256 (line in Coconut source)
                    finally: pass  #256 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asConduit(body(x)), (_Then(lambda _: _Under(_Resume(captured, ()), frame)), rest))  #257 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #259 (line in Coconut source)
            if TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #259 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Step):  #259 (line in Coconut source)
                _coconut_case_match_check_3 = True  #259 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #259 (line in Coconut source)
                return _coconut_tail_call_of(_return)(Yielded(x, _Resume(captured, ())), rest)  #260 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_For, _Step))  #262 (line in Coconut source)
                finally: pass  #262 (line in Coconut source)
            return _coconut_tail_call_of(_yield)(x, rest, (frame, captured))  #263 (line in Coconut source)
        return None  #246 (line in Coconut source)

_coconut_recursive_func_4 = _yield  #246 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_yield)  #246 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def _put_back(x: T.Any, frames: T.Any, captured: T.Any) -> T.Any:  #266 (line in Coconut source)
    while True:  #266 (line in Coconut source)
        if not frames:  #267 (line in Coconut source)
            return _coconut_tail_call_of(_reinstate)((), captured, ())  #268 (line in Coconut source)
        frame, rest = frames  #269 (line in Coconut source)
        _coconut_case_match_to_4 = frame  #270 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #271 (line in Coconut source)
        if TYPE_CHECKING:  #271 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #271 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Then):  #271 (line in Coconut source)
            _coconut_case_match_check_4 = True  #271 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                try: assert _coconut.isinstance(frame, _Then)  #271 (line in Coconut source)
                finally: pass  #271 (line in Coconut source)
            try:  #272 (line in Coconut source)
                _coconut_tre_check_0 = _put_back is _coconut_recursive_func_5  #272 (line in Coconut source)
            except _coconut.NameError:  #272 (line in Coconut source)
                _coconut_tre_check_0 = False  #272 (line in Coconut source)
            if _coconut_tre_check_0:  #272 (line in Coconut source)
                (x, frames, captured,) = (x, rest, (frame, captured),)  #272 (line in Coconut source)
                continue  #272 (line in Coconut source)
            else:  #272 (line in Coconut source)
                return _coconut_tail_call_of(_put_back)(x, rest, (frame, captured))  #272 (line in Coconut source)


        if _coconut_case_match_check_4 is False:  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #274 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_leftovers = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_ended = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #274 (line in Coconut source)
                source = _coconut_sentinel  #274 (line in Coconut source)
                leftovers = _coconut_sentinel  #274 (line in Coconut source)
                ended = _coconut_sentinel  #274 (line in Coconut source)
                finish = _coconut_sentinel  #274 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _Fused):  #274 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Fused and _coconut.len(_coconut_case_match_to_4) == 4 else _coconut_match_data_fields(_coconut_case_match_to_4, _Fused, '_Fused', 4)  #274 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #274 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_22[0]  #274 (line in Coconut source)
                    _coconut_match_set_name_leftovers = _coconut_match_temp_22[1]  #274 (line in Coconut source)
                    _coconut_match_set_name_ended = _coconut_match_temp_22[2]  #274 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_22[3]  #274 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #274 (line in Coconut source)
            if _coconut_case_match_check_4:  #274 (line in Coconut source)
                source = _coconut_match_set_name_source  #274 (line in Coconut source)
                leftovers = _coconut_match_set_name_leftovers  #274 (line in Coconut source)
                ended = _coconut_match_set_name_ended  #274 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #274 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #274 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)((), captured, (_Fused(source, (x, leftovers), ended, finish), rest))  #275 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #276 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_Then, _Fused))  #276 (line in Coconut source)
                finally: pass  #276 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_sentinel  #276 (line in Coconut source)
                back = _coconut_sentinel  #276 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _Feed):  #276 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Feed and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _Feed, '_Feed', 2)  #276 (line in Coconut source)
                if _coconut_match_temp_23 is not None:  #276 (line in Coconut source)
                    _coconut_match_set_name_back = _coconut_match_temp_23[1]  #276 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #276 (line in Coconut source)
            if _coconut_case_match_check_4:  #276 (line in Coconut source)
                back = _coconut_match_set_name_back  #276 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #276 (line in Coconut source)
                if TYPE_CHECKING:  #276 (line in Coconut source)
                    try: assert _coconut.isinstance(frame, _Feed)  #276 (line in Coconut source)
                    finally: pass  #276 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asConduit(back(x)), (_Then(lambda _: _Under(_Resume(captured, ()), frame)), rest))  #277 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #279 (line in Coconut source)
            if TYPE_CHECKING:  #279 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #279 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _Step):  #279 (line in Coconut source)
                _coconut_case_match_check_4 = True  #279 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #279 (line in Coconut source)
                return _coconut_tail_call_of(_return)(PutBack(x, _Resume(captured, ())), rest)  #280 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #282 (line in Coconut source)
            if TYPE_CHECKING:  #282 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_Feed, _Step))  #282 (line in Coconut source)
                finally: pass  #282 (line in Coconut source)
            return _coconut_tail_call_of(_put_back)(x, rest, (frame, captured))  #283 (line in Coconut source)
        return None  #266 (line in Coconut source)




_coconut_recursive_func_5 = _put_back  #266 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_back)  #266 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def runConduit(p: ConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #289 (line in Coconut source)
    """
    runConduit :: Monad m => ConduitT () Void m r -> m r
    -- a TypeError if it yields anything
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asConduit(p), ())  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConduit)  #289 (line in Coconut source)


_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def runConduitPure(p: ConduitT[T.Any, T.Any, _coconut_typevar_R_5]) -> _coconut_typevar_R_5:  #297 (line in Coconut source)
    """
    runConduitPure :: ConduitT () Void Identity r -> r
    -- runs a conduit that doesn't have any effects, except that one that uses
    --  throwM, such as Data.Conduit.Attoparsec's sinkParser, raises the exception
    """  #302 (line in Coconut source)
    m: T.Any = runConduit(p)  #303 (line in Coconut source)
    if (isinstance)(m, ThrowM):  #304 (line in Coconut source)
        raise m.exc  #305 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)((asTypeOf)(m, Identity(None)))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConduitPure)  #297 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def runConduitRes(p: ConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #309 (line in Coconut source)
    """
    runConduitRes :: MonadUnliftIO m => ConduitT () Void (ResourceT m) r -> m r
    -- runs a conduit that uses resources, such as files, and frees them
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(runResourceT)(runConduit(p))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConduitRes)  #309 (line in Coconut source)


_coconut_typevar_I_6 = _coconut.typing.TypeVar("_coconut_typevar_I_6", infer_variance=True)  #317 (line in Coconut source)
_coconut_typevar_O_6 = _coconut.typing.TypeVar("_coconut_typevar_O_6", infer_variance=True)  #317 (line in Coconut source)
_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #317 (line in Coconut source)

def step(p: ConduitT[_coconut_typevar_I_6, _coconut_typevar_O_6, _coconut_typevar_R_6]) -> ConduitT[T.Any, T.Any, Stepped[_coconut_typevar_I_6, _coconut_typevar_O_6, _coconut_typevar_R_6]]:  #317 (line in Coconut source)
    """
    step(p) runs p until it finishes, awaits, yields, or puts something back.
    It's what to write a conduit with when that has to look inside of another
    one, as zipSources does.
    """  #322 (line in Coconut source)
    return _Under(p, _Step())  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(step)  #317 (line in Coconut source)


def through(run: _coconut.typing.Callable[[T.Any], T.Any], go_on: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> _C:  #326 (line in Coconut source)
    """
    through(run, go_on, p) changes the monad that p runs in: p goes up to
    whatever it does next as one action of its own monad, which run turns into
    an action of another, and go_on makes the rest of the conduit from that
    action's result. It's what transPipe and Data.Conduit.Lift are made of.
    """  #332 (line in Coconut source)
    return _Under(_done, _Then(lambda _: _Under(_Action(run(runConduit(step(p)))), _Then(go_on))))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(through)  #326 (line in Coconut source)


if TYPE_CHECKING:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    def proceed(done: _coconut.typing.Callable[[T.Any], T.Any], again: _coconut.typing.Callable[[T.Any], _C], stepped: Stepped[T.Any, T.Any, T.Any]) -> _C:  #336 (line in Coconut source)
        """
    proceed(done, again, stepped) is the conduit that goes on from stepped, by
    returning done(result), or by doing what it did and then going on with
    again(the rest of the conduit).
    """  #336 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #336 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(done: _coconut.typing.Callable[[T.Any], T.Any], again: _coconut.typing.Callable[[T.Any], _C], stepped: Stepped[T.Any, T.Any, T.Any]) -> None:  #336 (line in Coconut source)
        if _coconut.isinstance(stepped, Finished) or _coconut.isinstance(stepped, Awaited) or _coconut.isinstance(stepped, Yielded) or _coconut.isinstance(stepped, PutBack):  #336 (line in Coconut source)
            pass  #336 (line in Coconut source)
        else:  #336 (line in Coconut source)
            _coconut.match_must_be_total(stepped)  #336 (line in Coconut source)

else:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    @_coconut_match_params('3 done, again, stepped', {"done": '_coconut.typing.Callable[[T.Any], T.Any]', "again": '_coconut.typing.Callable[[T.Any], _C]', "stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": '_C'})  #341 (line in Coconut source)
    def proceed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)
        """
    proceed(done, again, stepped) is the conduit that goes on from stepped, by
    returning done(result), or by doing what it did and then going on with
    again(the rest of the conduit).
    """  #336 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #336 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

        if TYPE_CHECKING:  #336 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #336 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
        if not _coconut_match_check_0:  #343 (line in Coconut source)
            if TYPE_CHECKING:  #343 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #343 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #343 (line in Coconut source)
                done = _coconut_sentinel  #343 (line in Coconut source)
                result = _coconut_sentinel  #343 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #343 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[0]  #343 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2]  #343 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Finished):  #343 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Finished and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, Finished, 'Finished', 1)  #343 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #343 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_25[0]  #343 (line in Coconut source)
                        if not _coconut_match_kwargs:  #343 (line in Coconut source)
                            _coconut_match_check_0 = True  #343 (line in Coconut source)
            if _coconut_match_check_0:  #343 (line in Coconut source)
                done = _coconut_match_set_name_done  #343 (line in Coconut source)
                result = _coconut_match_set_name_result  #343 (line in Coconut source)

                return _Return(done(result))  #343 (line in Coconut source)

        if not _coconut_match_check_0:  #344 (line in Coconut source)
            if TYPE_CHECKING:  #344 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #344 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_sentinel  #344 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_sentinel  #344 (line in Coconut source)
                again = _coconut_sentinel  #344 (line in Coconut source)
                resume = _coconut_sentinel  #344 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #344 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #344 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2]  #344 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Awaited):  #344 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Awaited and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, Awaited, 'Awaited', 1)  #344 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #344 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_27[0]  #344 (line in Coconut source)
                        if not _coconut_match_kwargs:  #344 (line in Coconut source)
                            _coconut_match_check_0 = True  #344 (line in Coconut source)
            if _coconut_match_check_0:  #344 (line in Coconut source)
                again = _coconut_match_set_name_again  #344 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #344 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Await(), (lambda x: again(resume(x))))  #344 (line in Coconut source)

        if not _coconut_match_check_0:  #345 (line in Coconut source)
            if TYPE_CHECKING:  #345 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #345 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_sentinel  #345 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #345 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #345 (line in Coconut source)
                again = _coconut_sentinel  #345 (line in Coconut source)
                x = _coconut_sentinel  #345 (line in Coconut source)
                rest = _coconut_sentinel  #345 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #345 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #345 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2]  #345 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Yielded):  #345 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Yielded and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, Yielded, 'Yielded', 2)  #345 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #345 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29[0]  #345 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_29[1]  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_0 = True  #345 (line in Coconut source)
            if _coconut_match_check_0:  #345 (line in Coconut source)
                again = _coconut_match_set_name_again  #345 (line in Coconut source)
                x = _coconut_match_set_name_x  #345 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #345 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Yield(x), (lambda _: again(rest)))  #345 (line in Coconut source)

        if not _coconut_match_check_0:  #346 (line in Coconut source)
            if TYPE_CHECKING:  #346 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #346 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_sentinel  #346 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #346 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #346 (line in Coconut source)
                again = _coconut_sentinel  #346 (line in Coconut source)
                x = _coconut_sentinel  #346 (line in Coconut source)
                rest = _coconut_sentinel  #346 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #346 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #346 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2]  #346 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, PutBack):  #346 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is PutBack and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, PutBack, 'PutBack', 2)  #346 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #346 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[0]  #346 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_31[1]  #346 (line in Coconut source)
                        if not _coconut_match_kwargs:  #346 (line in Coconut source)
                            _coconut_match_check_0 = True  #346 (line in Coconut source)
            if _coconut_match_check_0:  #346 (line in Coconut source)
                again = _coconut_match_set_name_again  #346 (line in Coconut source)
                x = _coconut_match_set_name_x  #346 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #346 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Leftover(x), (lambda _: again(rest)))  #346 (line in Coconut source)


# Making conduits:


#: await :: Monad m => ConduitT i o m (Maybe i)
#: -- the next input, or Nothing if there won't be any more

        if _coconut_match_check_0 is False:  #336 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def proceed:', _coconut_match_args, _coconut_match_kwargs)  #336 (line in Coconut source)




await_: ConduitT[T.Any, T.Any, Maybe[T.Any]] = _Await()  #354 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #354 (line in Coconut source)


_coconut_typevar_O_7 = _coconut.typing.TypeVar("_coconut_typevar_O_7", infer_variance=True)  #357 (line in Coconut source)

def yield_(x: _coconut_typevar_O_7) -> ConduitT[T.Any, _coconut_typevar_O_7, Unit]:  #357 (line in Coconut source)
    """
    yield :: Monad m => o -> ConduitT i o m ()
    -- (nothing after it runs if whatever is downstream finishes first)
    """  #361 (line in Coconut source)
    return _Yield(x)  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yield_)  #357 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def yieldM(m: T.Any) -> ConduitT[T.Any, T.Any, Unit]:  #365 (line in Coconut source)
    """
    yieldM :: Monad m => m o -> ConduitT i o m ()
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(m), _Yield)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yieldM)  #365 (line in Coconut source)


_coconut_typevar_I_7 = _coconut.typing.TypeVar("_coconut_typevar_I_7", infer_variance=True)  #372 (line in Coconut source)

def leftover(x: _coconut_typevar_I_7) -> ConduitT[_coconut_typevar_I_7, T.Any, Unit]:  #372 (line in Coconut source)
    """
    leftover :: i -> ConduitT i o m ()
    -- puts an input back, so that it's what the next await gives. It's only for
    --  something that was awaited: it's lost if this is the last conduit that
    --  reads from what's upstream.
    """  #378 (line in Coconut source)
    return _Leftover(x)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftover)  #372 (line in Coconut source)


_coconut_typevar_I_8 = _coconut.typing.TypeVar("_coconut_typevar_I_8", infer_variance=True)  #382 (line in Coconut source)
_coconut_typevar_O_8 = _coconut.typing.TypeVar("_coconut_typevar_O_8", infer_variance=True)  #382 (line in Coconut source)

def awaitForever(func: _coconut.typing.Callable[[_coconut_typevar_I_8], ConduitT[_coconut_typevar_I_8, _coconut_typevar_O_8, T.Any]]) -> ConduitT[_coconut_typevar_I_8, _coconut_typevar_O_8, Unit]:  #382 (line in Coconut source)
    """
    awaitForever :: Monad m => (i -> ConduitT i o m r) -> ConduitT i o m ()
    -- runs func on every input
    """  #386 (line in Coconut source)
    return _Under(_Await(), _Then(_coconut_partial(_for_ever, func)))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(awaitForever)  #382 (line in Coconut source)


if TYPE_CHECKING:  #390 (line in Coconut source)
    def _for_ever(func: _coconut.typing.Callable[[T.Any], _C], x: Maybe[T.Any]) -> _C:  #390 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #390 (line in Coconut source)
else:  #390 (line in Coconut source)
    @_coconut_match_params('2 func, x', {"func": '_coconut.typing.Callable[[T.Any], _C]', "x": 'Maybe[T.Any]', "return": '_C'})  #390 (line in Coconut source)
    def _for_ever(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #390 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #390 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #390 (line in Coconut source)

        if TYPE_CHECKING:  #390 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #390 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #390 (line in Coconut source)
        if not _coconut_match_check_1:  #392 (line in Coconut source)
            if TYPE_CHECKING:  #392 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #392 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #392 (line in Coconut source)
                func = _coconut_sentinel  #392 (line in Coconut source)
                x = _coconut_sentinel  #392 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #392 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #392 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #392 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Just):  #392 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Just, 'Just', 1)  # type: _coconut_matched_fields  #392 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #392 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33[0]  #392 (line in Coconut source)
                        if not _coconut_match_kwargs:  #392 (line in Coconut source)
                            _coconut_match_check_1 = True  #392 (line in Coconut source)
            if _coconut_match_check_1:  #392 (line in Coconut source)
                func = _coconut_match_set_name_func  #392 (line in Coconut source)
                x = _coconut_match_set_name_x  #392 (line in Coconut source)

                return _Under(func(x), _Then(lambda _: awaitForever(func)))  #392 (line in Coconut source)

        if not _coconut_match_check_1:  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #393 (line in Coconut source)
            if _coconut_match_args_len == 2:  #393 (line in Coconut source)
                if not _coconut_match_kwargs:  #393 (line in Coconut source)
                    _coconut_match_check_1 = True  #393 (line in Coconut source)
            if _coconut_match_check_1:  #393 (line in Coconut source)

                return _done  #393 (line in Coconut source)


# The same type covers all of these:

#: toProducer :: Monad m => ConduitT () a m () -> ConduitT i a m ()

        if _coconut_match_check_1 is False:  #390 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _for_ever:', _coconut_match_args, _coconut_match_kwargs)  #390 (line in Coconut source)




toProducer = asConduit  #399 (line in Coconut source)
#: toConsumer :: Monad m => ConduitT a Void m b -> ConduitT a o m b
toConsumer = asConduit  #401 (line in Coconut source)


_coconut_typevar_I_9 = _coconut.typing.TypeVar("_coconut_typevar_I_9", infer_variance=True)  #404 (line in Coconut source)
_coconut_typevar_O_9 = _coconut.typing.TypeVar("_coconut_typevar_O_9", infer_variance=True)  #404 (line in Coconut source)
_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #404 (line in Coconut source)

@_coconut_tco  #404 (line in Coconut source)
def bracketP(acquire: T.Any, free: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], ConduitT[_coconut_typevar_I_9, _coconut_typevar_O_9, _coconut_typevar_R_7]]) -> ConduitT[_coconut_typevar_I_9, _coconut_typevar_O_9, _coconut_typevar_R_7]:  #404 (line in Coconut source)
    """
    bracketP :: MonadResource m => IO a -> (a -> IO ()) -> (a -> ConduitT i o m r) -> ConduitT i o m r
    -- bracket, for a conduit in a ResourceT: the resource is freed when use
    --  finishes, or at the end of the ResourceT if it doesn't get that far
    """  #409 (line in Coconut source)
    @_coconut_tco  #410 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #410 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #410 (line in Coconut source)
        _coconut_match_check_2 = False  #410 (line in Coconut source)
        if TYPE_CHECKING:  #410 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_sentinel  #410 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #410 (line in Coconut source)
            key = _coconut_sentinel  #410 (line in Coconut source)
            x = _coconut_sentinel  #410 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #411 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #410 (line in Coconut source)
        if _coconut_match_args_len == 1:  #410 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_args[0]  #410 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #410 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_34[0]  #410 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_34[1]  #410 (line in Coconut source)
                if not _coconut_match_kwargs:  #410 (line in Coconut source)
                    _coconut_match_check_2 = True  #410 (line in Coconut source)
        if _coconut_match_check_2:  #410 (line in Coconut source)
            key = _coconut_match_set_name_key  #410 (line in Coconut source)
            x = _coconut_match_set_name_x  #410 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #410 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_Action(allocate(acquire, free)) `bind` (def ((key, x)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #410 (line in Coconut source)
        if _coconut_match_check_2 is False:  #410 (line in Coconut source)
            raise _coconut_FunctionMatchError('_Action(allocate(acquire, free)) `bind` (def ((key, x)) => (', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)
        return _coconut_tail_call_of((bind))(use(x), (lambda result: (bind)(_Action(release(key)), const(_Return(result)))))  #411 (line in Coconut source)

    return _coconut_tail_call_of((bind))(_Action(allocate(acquire, free)), (_coconut_lambda_0))  #410 (line in Coconut source)


# Connecting conduits:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketP)  #404 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #418 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #418 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #418 (line in Coconut source)
_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #418 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def fuse(source: ConduitT[_coconut_typevar_A_0, _coconut_typevar_B_0, T.Any], sink: ConduitT[_coconut_typevar_B_0, _coconut_typevar_C_0, _coconut_typevar_R_8]) -> ConduitT[_coconut_typevar_A_0, _coconut_typevar_C_0, _coconut_typevar_R_8]:  #418 (line in Coconut source)
    """
    (.|) :: Monad m => ConduitT a b m () -> ConduitT b c m r -> ConduitT a c m r
    fuse = (.|) = (=$=) = ($=) = (=$)
    -- what source yields is what sink awaits. It all finishes when sink does.
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(asConduit(sink).after)(source)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuse)  #418 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #427 (line in Coconut source)
_coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #427 (line in Coconut source)

@_coconut_tco  #427 (line in Coconut source)
def connect(source: ConduitT[T.Any, _coconut_typevar_A_1, T.Any], sink: ConduitT[_coconut_typevar_A_1, T.Any, _coconut_typevar_R_9]) -> T.Any:  #427 (line in Coconut source)
    """
    connect :: Monad m => ConduitT () a m () -> ConduitT a Void m r -> m r
    connect = ($$)
    -- runConduit(source .| sink)
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(runConduit)(fuse(source, sink))  #433 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #427 (line in Coconut source)


_coconut_op_U2e_U7c = _coconut_op_U3d_U24_U3d = _coconut_op_U24_U3d = _coconut_op_U3d_U24 = fuse  #442 (line in Coconut source)
_coconut_op_U24_U24 = connect  #443 (line in Coconut source)


def _fused_with(finish: T.Any, source: _C, sink: _C) -> _C:  #446 (line in Coconut source)
    return _Under(sink, _Fused(source, (), nothing, finish))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fused_with)  #446 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #449 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #449 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #449 (line in Coconut source)
_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #449 (line in Coconut source)
_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #449 (line in Coconut source)

@_coconut_tco  #449 (line in Coconut source)
def fuseBothMaybe(  #449 (line in Coconut source)
    source: ConduitT[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_R_10], sink: ConduitT[_coconut_typevar_B_1, _coconut_typevar_C_1, _coconut_typevar_S_4]  #450 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_2, _coconut_typevar_C_1, (_coconut.typing.Tuple[Maybe[_coconut_typevar_R_10], _coconut_typevar_S_4])]:  #451 (line in Coconut source)
    """
    fuseBothMaybe :: Monad m => ConduitT a b m r1 -> ConduitT b c m r2 -> ConduitT a c m (Maybe r1, r2)
    -- fuse, with source's result as well if it finished
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(_fused_with)(lambda result, _rest, _leftovers, ended: _Return((ended, result)), source, sink)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseBothMaybe)  #449 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #459 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #459 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #459 (line in Coconut source)
_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #459 (line in Coconut source)
_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #459 (line in Coconut source)

@_coconut_tco  #459 (line in Coconut source)
def fuseBoth(source: ConduitT[_coconut_typevar_A_3, _coconut_typevar_B_2, _coconut_typevar_R_11], sink: ConduitT[_coconut_typevar_B_2, _coconut_typevar_C_2, _coconut_typevar_S_5]) -> ConduitT[_coconut_typevar_A_3, _coconut_typevar_C_2, (_coconut.typing.Tuple[_coconut_typevar_R_11, _coconut_typevar_S_5])]:  #459 (line in Coconut source)
    """
    fuseBoth :: Monad m => ConduitT a b m r1 -> ConduitT b c m r2 -> ConduitT a c m (r1, r2)
    -- fuse, with source's result as well: it's run to its end, even if sink
    --  finishes before that
    """  #464 (line in Coconut source)
    return _coconut_tail_call_of(_fused_with)(lambda result, rest, _leftovers, ended: _result_of(rest, ended).__fmap__(lambda x: (x, result)), source, sink)  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseBoth)  #459 (line in Coconut source)


if TYPE_CHECKING:  #468 (line in Coconut source)
    def _result_of(source: _C, ended: Maybe[T.Any]) -> _C:  #468 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #468 (line in Coconut source)
else:  #468 (line in Coconut source)
    @_coconut_match_params('2 source, ended', {"source": '_C', "ended": 'Maybe[T.Any]', "return": '_C'})  #468 (line in Coconut source)
    def _result_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #468 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #468 (line in Coconut source)

        if TYPE_CHECKING:  #468 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #468 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #468 (line in Coconut source)
        if not _coconut_match_check_3:  #470 (line in Coconut source)
            if TYPE_CHECKING:  #470 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #470 (line in Coconut source)
                x = _coconut_sentinel  #470 (line in Coconut source)
            if _coconut_match_args_len == 2:  #470 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #470 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Just):  #470 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Just, 'Just', 1)  # type: _coconut_matched_fields  #470 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #470 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_36[0]  #470 (line in Coconut source)
                        if not _coconut_match_kwargs:  #470 (line in Coconut source)
                            _coconut_match_check_3 = True  #470 (line in Coconut source)
            if _coconut_match_check_3:  #470 (line in Coconut source)
                x = _coconut_match_set_name_x  #470 (line in Coconut source)

                return _Return(x)  #470 (line in Coconut source)

        if not _coconut_match_check_3:  #471 (line in Coconut source)
            if TYPE_CHECKING:  #471 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #471 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #471 (line in Coconut source)
                source = _coconut_sentinel  #471 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("source" not in _coconut_match_kwargs):  #471 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_args[0]  #471 (line in Coconut source)
                if not _coconut_match_kwargs:  #471 (line in Coconut source)
                    _coconut_match_check_3 = True  #471 (line in Coconut source)
            if _coconut_match_check_3:  #471 (line in Coconut source)
                source = _coconut_match_set_name_source  #471 (line in Coconut source)

                return _Under(source, _For(const(_done)))  #471 (line in Coconut source)



        if _coconut_match_check_3 is False:  #468 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result_of:', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #474 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #474 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #474 (line in Coconut source)
_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #474 (line in Coconut source)

@_coconut_tco  #474 (line in Coconut source)
def fuseUpstream(source: ConduitT[_coconut_typevar_A_4, _coconut_typevar_B_3, _coconut_typevar_R_12], sink: ConduitT[_coconut_typevar_B_3, _coconut_typevar_C_3, T.Any]) -> ConduitT[_coconut_typevar_A_4, _coconut_typevar_C_3, _coconut_typevar_R_12]:  #474 (line in Coconut source)
    """
    fuseUpstream :: Monad m => ConduitT a b m r -> ConduitT b c m () -> ConduitT a c m r
    -- fuseBoth, with only source's result
    """  #478 (line in Coconut source)
    return _coconut_tail_call_of(fuseBoth(source, sink).__fmap__)(_coconut.operator.itemgetter((0)))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseUpstream)  #474 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #482 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #482 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #482 (line in Coconut source)
_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #482 (line in Coconut source)

@_coconut_tco  #482 (line in Coconut source)
def fuseReturnLeftovers(  #482 (line in Coconut source)
    source: ConduitT[_coconut_typevar_A_5, _coconut_typevar_B_4, T.Any], sink: ConduitT[_coconut_typevar_B_4, _coconut_typevar_C_4, _coconut_typevar_R_13]  #483 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_5, _coconut_typevar_C_4, (_coconut.typing.Tuple[_coconut_typevar_R_13, T.List[_coconut_typevar_B_4]])]:  #484 (line in Coconut source)
    """
    fuseReturnLeftovers :: Monad m => ConduitT a b m () -> ConduitT b c m r -> ConduitT a c m (r, [b])
    -- fuse, with whatever sink put back at the end
    """  #488 (line in Coconut source)
    return _coconut_tail_call_of(_fused_with)(lambda result, _rest, leftovers, _ended: _Return((result, _cells(leftovers))), source, sink)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseReturnLeftovers)  #482 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #492 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #492 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #492 (line in Coconut source)
_coconut_typevar_R_14 = _coconut.typing.TypeVar("_coconut_typevar_R_14", infer_variance=True)  #492 (line in Coconut source)

@_coconut_tco  #492 (line in Coconut source)
def fuseLeftovers(  #492 (line in Coconut source)
    func: _coconut.typing.Callable[[T.List[_coconut_typevar_B_5]], _coconut.typing.Iterable[_coconut_typevar_A_6]], source: ConduitT[_coconut_typevar_A_6, _coconut_typevar_B_5, T.Any], sink: ConduitT[_coconut_typevar_B_5, _coconut_typevar_C_5, _coconut_typevar_R_14]  #493 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_6, _coconut_typevar_C_5, _coconut_typevar_R_14]:  #494 (line in Coconut source)
    """
    fuseLeftovers :: Monad m => ([b] -> [a]) -> ConduitT a b m () -> ConduitT b c m r -> ConduitT a c m r
    -- fuse, where func makes what to put back from what sink put back
    """  #498 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #499 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #499 (line in Coconut source)
        _coconut_match_check_4 = False  #499 (line in Coconut source)
        if TYPE_CHECKING:  #499 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_sentinel  #499 (line in Coconut source)
            _coconut_match_set_name_leftovers = _coconut_sentinel  #499 (line in Coconut source)
            result = _coconut_sentinel  #499 (line in Coconut source)
            leftovers = _coconut_sentinel  #499 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #500 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #499 (line in Coconut source)
        if _coconut_match_args_len == 1:  #499 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_args[0]  #499 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_37) == 2):  #499 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_37[0]  #499 (line in Coconut source)
                _coconut_match_set_name_leftovers = _coconut_match_temp_37[1]  #499 (line in Coconut source)
                if not _coconut_match_kwargs:  #499 (line in Coconut source)
                    _coconut_match_check_4 = True  #499 (line in Coconut source)
        if _coconut_match_check_4:  #499 (line in Coconut source)
            result = _coconut_match_set_name_result  #499 (line in Coconut source)
            leftovers = _coconut_match_set_name_leftovers  #499 (line in Coconut source)
        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #499 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fuseReturnLeftovers(source, sink) `bind` (def ((result, leftovers)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #499 (line in Coconut source)
        if _coconut_match_check_4 is False:  #499 (line in Coconut source)
            raise _coconut_FunctionMatchError('fuseReturnLeftovers(source, sink) `bind` (def ((result, leftovers)) => (', _coconut_match_args, _coconut_match_kwargs)  #499 (line in Coconut source)
        return (_Under(_in_order(_Leftover, list(reversed(list(func(leftovers))))), _Then(lambda _: _Return(result))))  #500 (line in Coconut source)

    return _coconut_tail_call_of((bind))(fuseReturnLeftovers(source, sink), (_coconut_lambda_1))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseLeftovers)  #492 (line in Coconut source)


def _cells(linked: T.Any) -> T.List[T.Any]:  #504 (line in Coconut source)
    return list(unfold(lambda cell: cell or None, linked))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cells)  #504 (line in Coconut source)


def _in_order(func: _coconut.typing.Callable[[T.Any], _C], xs: T.Any) -> _C:  #507 (line in Coconut source)
    """func on each of xs, which can be any iterable."""  #508 (line in Coconut source)
# every run of the conduit starts from the beginning, so an iterator is
#  shared with a tee object, which is never advanced itself
    shared = _tee(xs, 1)[0] if iter(xs) is xs else xs  #511 (line in Coconut source)
    return _Under(_done, _Then(lambda _: _each(func, _tee(shared, 1)[0])))  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #507 (line in Coconut source)


def _each(func: _coconut.typing.Callable[[T.Any], _C], start: T.Any) -> _C:  #515 (line in Coconut source)
    _coconut_match_to_0 = _copy(start)  #516 (line in Coconut source)
    _coconut_match_check_5 = False  #516 (line in Coconut source)
    if TYPE_CHECKING:  #516 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #516 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #516 (line in Coconut source)
        x = _coconut_sentinel  #516 (line in Coconut source)
        rest = _coconut_sentinel  #516 (line in Coconut source)
    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable)):  #516 (line in Coconut source)
        _coconut_match_temp_38 = _coconut.iter(_coconut_match_to_0)  #516 (line in Coconut source)
        _coconut_match_temp_39 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_38, _coconut.slice(None, 1)))  #516 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_39) == 1:  #516 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_39[0]  #516 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_38  #516 (line in Coconut source)
            _coconut_match_check_5 = True  #516 (line in Coconut source)
    if _coconut_match_check_5:  #516 (line in Coconut source)
        x = _coconut_match_set_name_x  #516 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #516 (line in Coconut source)
    if _coconut_match_check_5:  #516 (line in Coconut source)
        return _Under(func(x), _Then(lambda _: _each(func, _tee(rest, 1)[0])))  #517 (line in Coconut source)
    return _done  #518 (line in Coconut source)


# Running part of a source, and then going on with the rest:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #515 (line in Coconut source)


_coconut_typevar_I_10 = _coconut.typing.TypeVar("_coconut_typevar_I_10", infer_variance=True)  #524 (line in Coconut source)
_coconut_typevar_O_10 = _coconut.typing.TypeVar("_coconut_typevar_O_10", infer_variance=True)  #524 (line in Coconut source)
_coconut_typevar_R_15 = _coconut.typing.TypeVar("_coconut_typevar_R_15", infer_variance=True)  #524 (line in Coconut source)
if TYPE_CHECKING:  #524 (line in Coconut source)
    class _coconut_data_fields_SealedConduitT(_coconut.typing.Tuple['ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]):  #524 (line in Coconut source)
        __match_args__ = ('conduit',)  #524 (line in Coconut source)
        def __new__(cls, conduit: 'ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]'):  #524 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #524 (line in Coconut source)
        @_coconut.property  #524 (line in Coconut source)
        def conduit(self) -> 'ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]':  #524 (line in Coconut source)
            raise _coconut.NotImplementedError()  #524 (line in Coconut source)
else:  #524 (line in Coconut source)
    class _coconut_data_fields_SealedConduitT(_coconut.typing.NamedTuple("SealedConduitT", [("conduit", 'ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]')]), _coconut.typing.Generic[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]):  #524 (line in Coconut source)
        __slots__ = ()  #524 (line in Coconut source)
class SealedConduitT(_coconut_data_fields_SealedConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15], _coconut.typing.Generic[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]):  #524 (line in Coconut source)
    """
    newtype SealedConduitT i o m r
    -- what's left of a conduit that has been run in part
    """  #528 (line in Coconut source)
    __slots__ = ()  #524 (line in Coconut source)
    _coconut_is_data = True  #524 (line in Coconut source)
    __match_args__ = ('conduit',)  #524 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #524 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #524 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #524 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #524 (line in Coconut source)
    def __eq__(self, other):  #524 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #524 (line in Coconut source)
    def __hash__(self):  #524 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #524 (line in Coconut source)
    if not TYPE_CHECKING:  #524 (line in Coconut source)
        conduit: ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]  #524 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #524 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #524 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #524 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #524 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conduit,) = _coconut.data_field_getters(1)  #524 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #524 (line in Coconut source)

    def __repr__(self) -> str:  #529 (line in Coconut source)
        return "<SealedConduitT>"  #529 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('conduit',))  #529 (line in Coconut source)

_coconut_typevar_I_11 = _coconut.typing.TypeVar("_coconut_typevar_I_11", infer_variance=True)  #532 (line in Coconut source)
_coconut_typevar_O_11 = _coconut.typing.TypeVar("_coconut_typevar_O_11", infer_variance=True)  #532 (line in Coconut source)
_coconut_typevar_R_16 = _coconut.typing.TypeVar("_coconut_typevar_R_16", infer_variance=True)  #532 (line in Coconut source)

def sealConduitT(p: ConduitT[_coconut_typevar_I_11, _coconut_typevar_O_11, _coconut_typevar_R_16]) -> SealedConduitT[_coconut_typevar_I_11, _coconut_typevar_O_11, _coconut_typevar_R_16]:  #532 (line in Coconut source)
    """
    sealConduitT :: ConduitT i o m r -> SealedConduitT i o m r
    """  #535 (line in Coconut source)
    return SealedConduitT(asConduit(p))  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sealConduitT)  #532 (line in Coconut source)


_coconut_typevar_I_12 = _coconut.typing.TypeVar("_coconut_typevar_I_12", infer_variance=True)  #539 (line in Coconut source)
_coconut_typevar_O_12 = _coconut.typing.TypeVar("_coconut_typevar_O_12", infer_variance=True)  #539 (line in Coconut source)
_coconut_typevar_R_17 = _coconut.typing.TypeVar("_coconut_typevar_R_17", infer_variance=True)  #539 (line in Coconut source)

def unsealConduitT(p: SealedConduitT[_coconut_typevar_I_12, _coconut_typevar_O_12, _coconut_typevar_R_17]) -> ConduitT[_coconut_typevar_I_12, _coconut_typevar_O_12, _coconut_typevar_R_17]:  #539 (line in Coconut source)
    """
    unsealConduitT :: Monad m => SealedConduitT i o m r -> ConduitT i o m r
    """  #542 (line in Coconut source)
    return p.conduit  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsealConduitT)  #539 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #546 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #546 (line in Coconut source)
_coconut_typevar_R_18 = _coconut.typing.TypeVar("_coconut_typevar_R_18", infer_variance=True)  #546 (line in Coconut source)

@_coconut_tco  #546 (line in Coconut source)
def connectResumeConduit(  #546 (line in Coconut source)
    source: SealedConduitT[_coconut_typevar_A_7, _coconut_typevar_B_6, T.Any], sink: ConduitT[_coconut_typevar_B_6, T.Any, _coconut_typevar_R_18]  #547 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_7, T.Any, (_coconut.typing.Tuple[SealedConduitT[_coconut_typevar_A_7, _coconut_typevar_B_6, T.Any], _coconut_typevar_R_18])]:  #548 (line in Coconut source)
    """
    connectResumeConduit :: Monad m => SealedConduitT a b m () -> ConduitT b Void m r -> ConduitT a Void m (SealedConduitT a b m (), r)
    connectResumeConduit = (=$$++)
    -- fuse, with what's left of source
    """  #553 (line in Coconut source)
    @_coconut_tco  #554 (line in Coconut source)
    def _coconut_where_at_end_0(result, rest, leftovers, ended):  #555 (line in Coconut source)
        again = _Return(ended.x) if (isinstance)(ended, Just) else rest  #556 (line in Coconut source)
        left = (bind)(_in_order(_Yield, _cells(leftovers)), const(again)) if leftovers else again  #557 (line in Coconut source)
        return _coconut_tail_call_of(_Return)((SealedConduitT(left), result))  #558 (line in Coconut source)



    return _coconut_tail_call_of(_fused_with)(_coconut_where_at_end_0, source.conduit, sink)  #554 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectResumeConduit)  #546 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #561 (line in Coconut source)
_coconut_typevar_R_19 = _coconut.typing.TypeVar("_coconut_typevar_R_19", infer_variance=True)  #561 (line in Coconut source)

@_coconut_tco  #561 (line in Coconut source)
def connectResume(source: SealedConduitT[T.Any, _coconut_typevar_A_8, T.Any], sink: ConduitT[_coconut_typevar_A_8, T.Any, _coconut_typevar_R_19]) -> T.Any:  #561 (line in Coconut source)
    """
    connectResume :: Monad m => SealedConduitT () a m () -> ConduitT a Void m r -> m (SealedConduitT () a m (), r)
    connectResume = ($$++)
    -- connect, with what's left of source
    """  #566 (line in Coconut source)
    return _coconut_tail_call_of(runConduit)(connectResumeConduit(source, sink))  #567 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectResume)  #561 (line in Coconut source)


_coconut_op_U24_U24_U2b_U2b = connectResume  #578 (line in Coconut source)
_coconut_op_U3d_U24_U24_U2b_U2b = connectResumeConduit  #579 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def _coconut_op_U24_U24_U2b(source: ConduitT[T.Any, T.Any, T.Any], sink: ConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #582 (line in Coconut source)
    """
    ($$+) :: Monad m => ConduitT () a m () -> ConduitT a Void m b -> m (SealedConduitT () a m (), b)
    -- connect, with what's left of source, to go on from with $$++ or $$+-
    """  #586 (line in Coconut source)
    return _coconut_tail_call_of(connectResume)(sealConduitT(source), sink)  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U24_U2b)  #582 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def _coconut_op_U24_U24_U2b_U2d(source: SealedConduitT[T.Any, T.Any, T.Any], sink: ConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #590 (line in Coconut source)
    """
    ($$+-) :: Monad m => SealedConduitT () a m () -> ConduitT a Void m b -> m b
    -- connects what was left of a source for the last time
    """  #594 (line in Coconut source)
    return _coconut_tail_call_of(connect)(source.conduit, sink)  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U24_U2b_U2d)  #590 (line in Coconut source)


def _coconut_op_U24_U3d_U2b(source: SealedConduitT[T.Any, T.Any, T.Any],  #599 (line in Coconut source)
    p: ConduitT[T.Any, T.Any, T.Any]) -> SealedConduitT[T.Any, T.Any, T.Any]:  #600 (line in Coconut source)
    """
    ($=+) :: Monad m => SealedConduitT () a m () -> ConduitT a b m () -> SealedConduitT () b m ()
    -- fuse, for what's left of a source
    """  #604 (line in Coconut source)
    return SealedConduitT(fuse(source.conduit, p))  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U3d_U2b)  #598 (line in Coconut source)


@_coconut_tco  #608 (line in Coconut source)
def _coconut_op_U3d_U24_U24_U2b(source: ConduitT[T.Any, T.Any, T.Any],  #609 (line in Coconut source)
    sink: ConduitT[T.Any, T.Any, T.Any]) -> ConduitT[T.Any, T.Any, T.Any]:  #610 (line in Coconut source)
    """
    (=$$+) :: Monad m => ConduitT a b m () -> ConduitT b Void m r -> ConduitT a Void m (SealedConduitT a b m (), r)
    -- fuse, with what's left of source, to go on from with =$$++ or =$$+-
    """  #614 (line in Coconut source)
    return _coconut_tail_call_of(connectResumeConduit)(sealConduitT(source), sink)  #615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U24_U24_U2b)  #608 (line in Coconut source)


@_coconut_tco  #618 (line in Coconut source)
def _coconut_op_U3d_U24_U24_U2b_U2d(source: SealedConduitT[T.Any, T.Any, T.Any],  #619 (line in Coconut source)
    sink: ConduitT[T.Any, T.Any, T.Any]) -> ConduitT[T.Any, T.Any, T.Any]:  #620 (line in Coconut source)
    """
    (=$$+-) :: Monad m => SealedConduitT i o m () -> ConduitT o Void m r -> ConduitT i Void m r
    """  #623 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(source.conduit, sink)  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U24_U24_U2b_U2d)  #618 (line in Coconut source)


@_coconut_tco  #627 (line in Coconut source)
def unconsM(source: SealedConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #627 (line in Coconut source)
    """
    unconsM :: Monad m => SealedConduitT () o m () -> m (Maybe (o, SealedConduitT () o m ()))
    -- the first output, and what's left after it
    """  #631 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda e: Just(e.x) if (isinstance)(e, Right) else nothing, unconsEitherM(source))  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unconsM)  #627 (line in Coconut source)


@_coconut_tco  #635 (line in Coconut source)
def unconsEitherM(source: SealedConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #635 (line in Coconut source)
    """
    unconsEitherM :: Monad m => SealedConduitT () o m r -> m (Either r (o, SealedConduitT () o m r))
    -- unconsM, with the source's result if it has ended
    """  #639 (line in Coconut source)
    if TYPE_CHECKING:  #640 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((x, SealedConduitT(rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #640 (line in Coconut source)
    else:  #640 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #640 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #640 (line in Coconut source)
            _coconut_match_check_6 = False  #640 (line in Coconut source)
            if TYPE_CHECKING:  #640 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #640 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #640 (line in Coconut source)
                x = _coconut_sentinel  #640 (line in Coconut source)
                rest = _coconut_sentinel  #640 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #640 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #640 (line in Coconut source)
            if _coconut_match_args_len == 1:  #640 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #640 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2):  #640 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_40[0]  #640 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_40[1]  #640 (line in Coconut source)
                    if not _coconut_match_kwargs:  #640 (line in Coconut source)
                        _coconut_match_check_6 = True  #640 (line in Coconut source)
            if _coconut_match_check_6:  #640 (line in Coconut source)
                x = _coconut_match_set_name_x  #640 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #640 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #640 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'runConduit(_next_output(source.conduit).__fmap__(fmap$(def ((x, rest)) => (x, SealedConduitT(rest)))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #640 (line in Coconut source)
            if _coconut_match_check_6 is False:  #640 (line in Coconut source)
                raise _coconut_FunctionMatchError('runConduit(_next_output(source.conduit).__fmap__(fmap$(def ((x, rest)) => (x, SealedConduitT(rest)))))', _coconut_match_args, _coconut_match_kwargs)  #640 (line in Coconut source)
            return (x, SealedConduitT(rest))  #640 (line in Coconut source)

    return _coconut_tail_call_of(runConduit)(_next_output(source.conduit).__fmap__(_coconut_lambda_partial(fmap, ((lambda _coconut_lambda_arg_0: ([((x, SealedConduitT(rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))))  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unconsEitherM)  #635 (line in Coconut source)


def _next_output(source: _C) -> ConduitT[T.Any, T.Any, Either[T.Any, (_coconut.typing.Tuple[T.Any, _C])]]:  #643 (line in Coconut source)
    """Runs a source, which gets no input, until it yields."""  #644 (line in Coconut source)
    if TYPE_CHECKING:  #646 (line in Coconut source)
        @_coconut_tco  #646 (line in Coconut source)
        def _coconut_where_as_either_0(stepped: Stepped[T.Any, T.Any, T.Any]) -> Either[T.Any, (_coconut.typing.Tuple[T.Any, _C])]:  #646 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #646 (line in Coconut source)
    else:  #646 (line in Coconut source)
        @_coconut_tco  #646 (line in Coconut source)
        @_coconut_match_params('1 stepped', {"stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": 'Either[T.Any, (_coconut.typing.Tuple[T.Any, _C])]'}, closure={"Stepped": lambda: Stepped, "T": lambda: T, "Either": lambda: Either, "_coconut": lambda: _coconut, "_C": lambda: _C})  #647 (line in Coconut source)
        def _coconut_where_as_either_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #646 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #646 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #646 (line in Coconut source)

            if TYPE_CHECKING:  #646 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #646 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #646 (line in Coconut source)
            if not _coconut_match_check_7:  #648 (line in Coconut source)
                if TYPE_CHECKING:  #648 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #648 (line in Coconut source)
                    x = _coconut_sentinel  #648 (line in Coconut source)
                if _coconut_match_args_len == 1:  #648 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #648 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, Finished):  #648 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Finished and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, Finished, 'Finished', 1)  #648 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #648 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_42[0]  #648 (line in Coconut source)
                            if not _coconut_match_kwargs:  #648 (line in Coconut source)
                                _coconut_match_check_7 = True  #648 (line in Coconut source)
                if _coconut_match_check_7:  #648 (line in Coconut source)
                    x = _coconut_match_set_name_x  #648 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(x)  #648 (line in Coconut source)

            if not _coconut_match_check_7:  #649 (line in Coconut source)
                if TYPE_CHECKING:  #649 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #649 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #649 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #649 (line in Coconut source)
                    x = _coconut_sentinel  #649 (line in Coconut source)
                    rest = _coconut_sentinel  #649 (line in Coconut source)
                if _coconut_match_args_len == 1:  #649 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #649 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, Yielded):  #649 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Yielded and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, Yielded, 'Yielded', 2)  #649 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #649 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_44[0]  #649 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_44[1]  #649 (line in Coconut source)
                            if not _coconut_match_kwargs:  #649 (line in Coconut source)
                                _coconut_match_check_7 = True  #649 (line in Coconut source)
                if _coconut_match_check_7:  #649 (line in Coconut source)
                    x = _coconut_match_set_name_x  #649 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #649 (line in Coconut source)

                    return _coconut_tail_call_of(Right)((x, rest))  #649 (line in Coconut source)

            if not _coconut_match_check_7:  #650 (line in Coconut source)
                if TYPE_CHECKING:  #650 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #650 (line in Coconut source)
                if _coconut_match_args_len == 1:  #650 (line in Coconut source)
                    if not _coconut_match_kwargs:  #650 (line in Coconut source)
                        _coconut_match_check_7 = True  #650 (line in Coconut source)
                if _coconut_match_check_7:  #650 (line in Coconut source)

                    raise AssertionError("a source that's fused has all of its input")  #651 (line in Coconut source)


# Changing conduits:



            if _coconut_match_check_7 is False:  #646 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def as_either:', _coconut_match_args, _coconut_match_kwargs)  #646 (line in Coconut source)




    return _Under(step(fuse(_done, source)), _Then(_coconut_base_compose(_coconut_where_as_either_0, (_Return, 0, False))))  #645 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_output)  #643 (line in Coconut source)


_coconut_typevar_I_13 = _coconut.typing.TypeVar("_coconut_typevar_I_13", infer_variance=True)  #657 (line in Coconut source)
_coconut_typevar_O_13 = _coconut.typing.TypeVar("_coconut_typevar_O_13", infer_variance=True)  #657 (line in Coconut source)
_coconut_typevar_R_20 = _coconut.typing.TypeVar("_coconut_typevar_R_20", infer_variance=True)  #657 (line in Coconut source)

@_coconut_tco  #657 (line in Coconut source)
def transPipe(nat: _coconut.typing.Callable[[T.Any], T.Any], p: ConduitT[_coconut_typevar_I_13, _coconut_typevar_O_13, _coconut_typevar_R_20]) -> ConduitT[_coconut_typevar_I_13, _coconut_typevar_O_13, _coconut_typevar_R_20]:  #657 (line in Coconut source)
    """
    transPipe :: Monad m => (forall a. m a -> n a) -> ConduitT i o m r -> ConduitT i o n r
    -- changes the inner monad (as hoist does). nat is run once for each part of
    --  the conduit between two awaits or yields, so one that starts a State
    --  starts it anew each time; use Data.Conduit.Lift for that.
    """  #663 (line in Coconut source)
    return _coconut_tail_call_of(through)(nat, _coconut_partial(proceed, ident, _coconut_partial(transPipe, nat)), p)  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transPipe)  #657 (line in Coconut source)


_coconut_typevar_I_14 = _coconut.typing.TypeVar("_coconut_typevar_I_14", infer_variance=True)  #667 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #667 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #667 (line in Coconut source)
_coconut_typevar_R_21 = _coconut.typing.TypeVar("_coconut_typevar_R_21", infer_variance=True)  #667 (line in Coconut source)

def mapOutput(func: _coconut.typing.Callable[[_coconut_typevar_A_9], _coconut_typevar_B_7], p: ConduitT[_coconut_typevar_I_14, _coconut_typevar_A_9, _coconut_typevar_R_21]) -> ConduitT[_coconut_typevar_I_14, _coconut_typevar_B_7, _coconut_typevar_R_21]:  #667 (line in Coconut source)
    """
    mapOutput :: Monad m => (o1 -> o2) -> ConduitT i o1 m r -> ConduitT i o2 m r
    """  #670 (line in Coconut source)
    return _Under(p, _For(_coconut_base_compose(func, (_Yield, 0, False))))  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapOutput)  #667 (line in Coconut source)


_coconut_typevar_I_15 = _coconut.typing.TypeVar("_coconut_typevar_I_15", infer_variance=True)  #674 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #674 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #674 (line in Coconut source)
_coconut_typevar_R_22 = _coconut.typing.TypeVar("_coconut_typevar_R_22", infer_variance=True)  #674 (line in Coconut source)

def mapOutputMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_10], Maybe[_coconut_typevar_B_8]], p: ConduitT[_coconut_typevar_I_15, _coconut_typevar_A_10, _coconut_typevar_R_22]) -> ConduitT[_coconut_typevar_I_15, _coconut_typevar_B_8, _coconut_typevar_R_22]:  #674 (line in Coconut source)
    """
    mapOutputMaybe :: Monad m => (o1 -> Maybe o2) -> ConduitT i o1 m r -> ConduitT i o2 m r
    -- leaves out the outputs that func gives Nothing for
    """  #678 (line in Coconut source)
    return _Under(p, _For(_coconut_base_compose(func, (_coconut_partial(_maybe_do, _Yield), 0, False))))  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapOutputMaybe)  #674 (line in Coconut source)


if TYPE_CHECKING:  #682 (line in Coconut source)
    @_coconut_tco  #682 (line in Coconut source)
    def _maybe_do(func: _coconut.typing.Callable[[T.Any], _C], x: Maybe[T.Any]) -> _C:  #682 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #682 (line in Coconut source)
else:  #682 (line in Coconut source)
    @_coconut_tco  #682 (line in Coconut source)
    @_coconut_match_params('2 func, x', {"func": '_coconut.typing.Callable[[T.Any], _C]', "x": 'Maybe[T.Any]', "return": '_C'})  #683 (line in Coconut source)
    def _maybe_do(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #682 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #682 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #682 (line in Coconut source)

        if TYPE_CHECKING:  #682 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #682 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #682 (line in Coconut source)
        if not _coconut_match_check_8:  #684 (line in Coconut source)
            if TYPE_CHECKING:  #684 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #684 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #684 (line in Coconut source)
                func = _coconut_sentinel  #684 (line in Coconut source)
                x = _coconut_sentinel  #684 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #684 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #684 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #684 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Just):  #684 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Just, 'Just', 1)  # type: _coconut_matched_fields  #684 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #684 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_46[0]  #684 (line in Coconut source)
                        if not _coconut_match_kwargs:  #684 (line in Coconut source)
                            _coconut_match_check_8 = True  #684 (line in Coconut source)
            if _coconut_match_check_8:  #684 (line in Coconut source)
                func = _coconut_match_set_name_func  #684 (line in Coconut source)
                x = _coconut_match_set_name_x  #684 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #684 (line in Coconut source)

        if not _coconut_match_check_8:  #685 (line in Coconut source)
            if TYPE_CHECKING:  #685 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #685 (line in Coconut source)
            if _coconut_match_args_len == 2:  #685 (line in Coconut source)
                if not _coconut_match_kwargs:  #685 (line in Coconut source)
                    _coconut_match_check_8 = True  #685 (line in Coconut source)
            if _coconut_match_check_8:  #685 (line in Coconut source)

                return _done  #685 (line in Coconut source)



        if _coconut_match_check_8 is False:  #682 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _maybe_do:', _coconut_match_args, _coconut_match_kwargs)  #682 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #688 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #688 (line in Coconut source)
_coconut_typevar_O_14 = _coconut.typing.TypeVar("_coconut_typevar_O_14", infer_variance=True)  #688 (line in Coconut source)
_coconut_typevar_R_23 = _coconut.typing.TypeVar("_coconut_typevar_R_23", infer_variance=True)  #688 (line in Coconut source)

def mapInput(func: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_9], back: _coconut.typing.Callable[[_coconut_typevar_B_9], Maybe[_coconut_typevar_A_11]], p: ConduitT[_coconut_typevar_B_9, _coconut_typevar_O_14, _coconut_typevar_R_23]) -> ConduitT[_coconut_typevar_A_11, _coconut_typevar_O_14, _coconut_typevar_R_23]:  #688 (line in Coconut source)
    """
    mapInput :: Monad m => (i1 -> i2) -> (i2 -> Maybe i1) -> ConduitT i2 o m r -> ConduitT i1 o m r
    -- back is the inverse of func, for inputs that p puts back
    """  #692 (line in Coconut source)
    return _Under(p, _Feed(await_.__fmap__(_coconut_partial(fmap, func)), _coconut_base_compose(back, (_coconut_partial(_maybe_do, _Leftover), 0, False))))  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapInput)  #688 (line in Coconut source)


_coconut_typevar_O_15 = _coconut.typing.TypeVar("_coconut_typevar_O_15", infer_variance=True)  #696 (line in Coconut source)
_coconut_typevar_R_24 = _coconut.typing.TypeVar("_coconut_typevar_R_24", infer_variance=True)  #696 (line in Coconut source)

def mapInputM(func: _coconut.typing.Callable[[T.Any], T.Any], back: _coconut.typing.Callable[[T.Any], T.Any], p: ConduitT[T.Any, _coconut_typevar_O_15, _coconut_typevar_R_24]) -> ConduitT[T.Any, _coconut_typevar_O_15, _coconut_typevar_R_24]:  #696 (line in Coconut source)
    """
    mapInputM :: Monad m => (i1 -> m i2) -> (i2 -> m (Maybe i1)) -> ConduitT i2 o m r -> ConduitT i1 o m r
    """  #699 (line in Coconut source)
    if TYPE_CHECKING:  #701 (line in Coconut source)
        @_coconut_tco  #701 (line in Coconut source)
        def _coconut_where_changed_0(x: Maybe[T.Any]) -> _C:  #701 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #701 (line in Coconut source)
    else:  #701 (line in Coconut source)
        @_coconut_tco  #701 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #702 (line in Coconut source)
        def _coconut_where_changed_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #701 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #701 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #701 (line in Coconut source)

            if TYPE_CHECKING:  #701 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #701 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #701 (line in Coconut source)
            if not _coconut_match_check_9:  #703 (line in Coconut source)
                if TYPE_CHECKING:  #703 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #703 (line in Coconut source)
                    x = _coconut_sentinel  #703 (line in Coconut source)
                if _coconut_match_args_len == 1:  #703 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #703 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, Just):  #703 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Just, 'Just', 1)  # type: _coconut_matched_fields  #703 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #703 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_48[0]  #703 (line in Coconut source)
                            if not _coconut_match_kwargs:  #703 (line in Coconut source)
                                _coconut_match_check_9 = True  #703 (line in Coconut source)
                if _coconut_match_check_9:  #703 (line in Coconut source)
                    x = _coconut_match_set_name_x  #703 (line in Coconut source)

                    return _coconut_tail_call_of(_Action(func(x)).__fmap__)(Just)  #703 (line in Coconut source)

            if not _coconut_match_check_9:  #704 (line in Coconut source)
                if TYPE_CHECKING:  #704 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #704 (line in Coconut source)
                if _coconut_match_args_len == 1:  #704 (line in Coconut source)
                    if not _coconut_match_kwargs:  #704 (line in Coconut source)
                        _coconut_match_check_9 = True  #704 (line in Coconut source)
                if _coconut_match_check_9:  #704 (line in Coconut source)

                    return _Return(nothing)  #704 (line in Coconut source)



            if _coconut_match_check_9 is False:  #701 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def changed:', _coconut_match_args, _coconut_match_kwargs)  #701 (line in Coconut source)




    return _Under(p, _Feed((bind)(await_, _coconut_where_changed_0), lambda x: (bind)(_Action(back(x)), _coconut_partial(_maybe_do, _Leftover))))  #700 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapInputM)  #696 (line in Coconut source)


_coconut_typevar_I_16 = _coconut.typing.TypeVar("_coconut_typevar_I_16", infer_variance=True)  #707 (line in Coconut source)
_coconut_typevar_O_16 = _coconut.typing.TypeVar("_coconut_typevar_O_16", infer_variance=True)  #707 (line in Coconut source)
_coconut_typevar_R_25 = _coconut.typing.TypeVar("_coconut_typevar_R_25", infer_variance=True)  #707 (line in Coconut source)

@_coconut_tco  #707 (line in Coconut source)
def catchC(p: ConduitT[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_R_25], handler: _coconut.typing.Callable[[T.Any], ConduitT[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_R_25]]) -> ConduitT[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_R_25]:  #707 (line in Coconut source)
    """
    catchC :: (MonadUnliftIO m, Exception e) => ConduitT i o m r -> (e -> ConduitT i o m r) -> ConduitT i o m r
    -- goes on with handler if p raises an exception (but not if something else
    --  does, up- or downstream). As with catch, handler gets the exceptions of
    --  the type that its parameter is annotated with.
    """  #713 (line in Coconut source)
    return _coconut_tail_call_of(through)(  #714 (line in Coconut source)
        lambda action: _catch_type(_handled_type(handler), fmap(Right, action), _coconut_base_compose(Left, (pure, 0, False))),  #715 (line in Coconut source)
        lambda tried: handler(tried.x) if (isinstance)(tried, Left) else proceed(ident, _coconut_complex_partial(catchC, {1: handler}, 2, ()), tried.x),  #716 (line in Coconut source)
        p)  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchC)  #707 (line in Coconut source)


_coconut_typevar_I_17 = _coconut.typing.TypeVar("_coconut_typevar_I_17", infer_variance=True)  #721 (line in Coconut source)
_coconut_typevar_O_17 = _coconut.typing.TypeVar("_coconut_typevar_O_17", infer_variance=True)  #721 (line in Coconut source)
_coconut_typevar_R_26 = _coconut.typing.TypeVar("_coconut_typevar_R_26", infer_variance=True)  #721 (line in Coconut source)

@_coconut_tco  #721 (line in Coconut source)
def handleC(handler: _coconut.typing.Callable[[T.Any], ConduitT[_coconut_typevar_I_17, _coconut_typevar_O_17, _coconut_typevar_R_26]], p: ConduitT[_coconut_typevar_I_17, _coconut_typevar_O_17, _coconut_typevar_R_26]) -> ConduitT[_coconut_typevar_I_17, _coconut_typevar_O_17, _coconut_typevar_R_26]:  #721 (line in Coconut source)
    """
    handleC :: (MonadUnliftIO m, Exception e) => (e -> ConduitT i o m r) -> ConduitT i o m r -> ConduitT i o m r
    """  #724 (line in Coconut source)
    return _coconut_tail_call_of(catchC)(p, handler)  #725 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleC)  #721 (line in Coconut source)


_coconut_typevar_I_18 = _coconut.typing.TypeVar("_coconut_typevar_I_18", infer_variance=True)  #728 (line in Coconut source)
_coconut_typevar_O_18 = _coconut.typing.TypeVar("_coconut_typevar_O_18", infer_variance=True)  #728 (line in Coconut source)
_coconut_typevar_R_27 = _coconut.typing.TypeVar("_coconut_typevar_R_27", infer_variance=True)  #728 (line in Coconut source)

@_coconut_tco  #728 (line in Coconut source)
def tryC(p: ConduitT[_coconut_typevar_I_18, _coconut_typevar_O_18, _coconut_typevar_R_27], exc_type: T.Any=Exception) -> ConduitT[_coconut_typevar_I_18, _coconut_typevar_O_18, Either[T.Any, _coconut_typevar_R_27]]:  #728 (line in Coconut source)
    """
    tryC :: (MonadUnliftIO m, Exception e) => ConduitT i o m r -> ConduitT i o m (Either e r)
    -- Left(e) if p raises an exc_type, as with try_
    """  #732 (line in Coconut source)
    return _coconut_tail_call_of(through)(  #733 (line in Coconut source)
        lambda action: _catch_type(exc_type, fmap(Right, action), _coconut_base_compose(Left, (pure, 0, False))),  #734 (line in Coconut source)
        lambda tried: _Return(tried) if (isinstance)(tried, Left) else proceed(ident, _coconut_complex_partial(tryC, {1: exc_type}, 2, ()), tried.x),  #735 (line in Coconut source)
        p.__fmap__(Right))  #736 (line in Coconut source)


# Conduits next to each other:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryC)  #728 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #743 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #743 (line in Coconut source)

@_coconut_tco  #743 (line in Coconut source)
def zipSources(source1: Source[_coconut_typevar_A_12], source2: Source[_coconut_typevar_B_10]) -> Source[(_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut_typevar_B_10])]:  #743 (line in Coconut source)
    """
    zipSources :: Monad m => ConduitT () a m () -> ConduitT () b m () -> ConduitT () (a, b) m ()
    -- pairs of what each yields, until either of them ends
    """  #747 (line in Coconut source)
    return _coconut_tail_call_of(_zip_sources)(lambda x, y: (x, y), source1, source2)  #748 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipSources)  #743 (line in Coconut source)


@_coconut_tco  #751 (line in Coconut source)
def zipSourcesApp(funcs: Source[T.Any], source: Source[T.Any]) -> Source[T.Any]:  #751 (line in Coconut source)
    """
    zipSourcesApp :: Monad m => ConduitT () (a -> b) m () -> ConduitT () a m () -> ConduitT () b m ()
    """  #754 (line in Coconut source)
    return _coconut_tail_call_of(_zip_sources)(lambda func, x: func(x), funcs, source)  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipSourcesApp)  #751 (line in Coconut source)


@_coconut_tco  #758 (line in Coconut source)
def _zip_sources(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], source1: _C, source2: _C) -> _C:  #758 (line in Coconut source)
    @_coconut_tco  #759 (line in Coconut source)
    def _coconut_where_first_0(output1):  #759 (line in Coconut source)
        if (isinstance)(output1, Left):  #760 (line in Coconut source)
            return _done  #760 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_next_output(source2), _coconut_partial(_coconut_where_second_0, output1.x))  #760 (line in Coconut source)


    @_coconut_match_params('1 _coconut_match_arg_0, output2')  #762 (line in Coconut source)
    def _coconut_where_second_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #762 (line in Coconut source)
        _coconut_match_check_10 = False  #762 (line in Coconut source)
        if TYPE_CHECKING:  #762 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #762 (line in Coconut source)
            _coconut_match_set_name_rest1 = _coconut_sentinel  #762 (line in Coconut source)
            _coconut_match_set_name_output2 = _coconut_sentinel  #762 (line in Coconut source)
            x = _coconut_sentinel  #762 (line in Coconut source)
            rest1 = _coconut_sentinel  #762 (line in Coconut source)
            output2 = _coconut_sentinel  #762 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #762 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #762 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("output2" in _coconut_match_kwargs)):  #762 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_args[0]  #762 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("output2")  #762 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_49) == 2):  #762 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_49[0]  #762 (line in Coconut source)
                _coconut_match_set_name_rest1 = _coconut_match_temp_49[1]  #762 (line in Coconut source)
                _coconut_match_set_name_output2 = _coconut_match_temp_50  #762 (line in Coconut source)
                if not _coconut_match_kwargs:  #762 (line in Coconut source)
                    _coconut_match_check_10 = True  #762 (line in Coconut source)
        if _coconut_match_check_10:  #762 (line in Coconut source)
            x = _coconut_match_set_name_x  #762 (line in Coconut source)
            rest1 = _coconut_match_set_name_rest1  #762 (line in Coconut source)
            output2 = _coconut_match_set_name_output2  #762 (line in Coconut source)
        if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #762 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def second((x, rest1), output2):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #762 (line in Coconut source)
        if _coconut_match_check_10 is False:  #762 (line in Coconut source)
            raise _coconut_FunctionMatchError('def second((x, rest1), output2):', _coconut_match_args, _coconut_match_kwargs)  #762 (line in Coconut source)

        _coconut_match_to_1 = output2  #763 (line in Coconut source)
        _coconut_match_check_11 = False  #763 (line in Coconut source)
        if TYPE_CHECKING:  #763 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #763 (line in Coconut source)
            _coconut_match_set_name_rest2 = _coconut_sentinel  #763 (line in Coconut source)
            y = _coconut_sentinel  #763 (line in Coconut source)
            rest2 = _coconut_sentinel  #763 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Right):  #763 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #763 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #763 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_temp_51[0]  #763 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 2):  #763 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_52[0]  #763 (line in Coconut source)
                    _coconut_match_set_name_rest2 = _coconut_match_temp_52[1]  #763 (line in Coconut source)
                    _coconut_match_check_11 = True  #763 (line in Coconut source)
        if _coconut_match_check_11:  #763 (line in Coconut source)
            y = _coconut_match_set_name_y  #763 (line in Coconut source)
            rest2 = _coconut_match_set_name_rest2  #763 (line in Coconut source)
        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #763 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Right((y, rest2)) in output2:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #763 (line in Coconut source)
        if _coconut_match_check_11:  #763 (line in Coconut source)
            return _Under(_Yield(func(x, y)), _Then(lambda _: _zip_sources(func, rest1, rest2)))  #764 (line in Coconut source)
        return _done  #765 (line in Coconut source)


    if TYPE_CHECKING:  #762 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_second_0)  # type: ignore  #762 (line in Coconut source)
        def _coconut_where_second_0(_coconut_match_arg_0: _coconut.typing.Any, /, output2: _coconut.typing.Any): ...  #762 (line in Coconut source)


    return _coconut_tail_call_of((bind))(_next_output(source1), _coconut_where_first_0)  #759 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zip_sources)  #758 (line in Coconut source)


_coconut_typevar_I_19 = _coconut.typing.TypeVar("_coconut_typevar_I_19", infer_variance=True)  #768 (line in Coconut source)
_coconut_typevar_O_19 = _coconut.typing.TypeVar("_coconut_typevar_O_19", infer_variance=True)  #768 (line in Coconut source)

@_coconut_tco  #768 (line in Coconut source)
def zipConduitApp(funcs: ConduitT[_coconut_typevar_I_19, _coconut_typevar_O_19, T.Any], p: ConduitT[_coconut_typevar_I_19, _coconut_typevar_O_19, T.Any]) -> ConduitT[_coconut_typevar_I_19, _coconut_typevar_O_19, T.Any]:  #768 (line in Coconut source)
    """
    zipConduitApp :: Monad m => ConduitT i o m (x -> y) -> ConduitT i o m x -> ConduitT i o m y
    """  #771 (line in Coconut source)
    return _coconut_tail_call_of(_zip_conduits)(lambda func, x: func(x), funcs, p)  #772 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipConduitApp)  #768 (line in Coconut source)


_coconut_typevar_I_20 = _coconut.typing.TypeVar("_coconut_typevar_I_20", infer_variance=True)  #775 (line in Coconut source)
_coconut_typevar_R_28 = _coconut.typing.TypeVar("_coconut_typevar_R_28", infer_variance=True)  #775 (line in Coconut source)
_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #775 (line in Coconut source)

@_coconut_tco  #775 (line in Coconut source)
def zipSinks(sink1: Sink[_coconut_typevar_I_20, _coconut_typevar_R_28], sink2: Sink[_coconut_typevar_I_20, _coconut_typevar_S_6]) -> Sink[_coconut_typevar_I_20, (_coconut.typing.Tuple[_coconut_typevar_R_28, _coconut_typevar_S_6])]:  #775 (line in Coconut source)
    """
    zipSinks :: Monad m => ConduitT i Void m r -> ConduitT i Void m r' -> ConduitT i Void m (r, r')
    -- gives the same input to both sinks
    """  #779 (line in Coconut source)
    return _coconut_tail_call_of(_zip_conduits)(lambda x, y: (x, y), sink1, sink2)  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipSinks)  #775 (line in Coconut source)


@_coconut_tco  #783 (line in Coconut source)
def _zip_conduits(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], p1: _C, p2: _C) -> _C:  #783 (line in Coconut source)
# (what one of them puts back is only for itself)
    return _coconut_tail_call_of((bind))(_until_await(fuse(_forward, p1)), (lambda stepped1:  #785 (line in Coconut source)
        ((bind)(_until_await(fuse(_forward, p2)), (lambda stepped2: _zip_steps(func, stepped1, stepped2))))))  #786 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zip_conduits)  #783 (line in Coconut source)


if TYPE_CHECKING:  #790 (line in Coconut source)
    @_coconut_tco  #790 (line in Coconut source)
    def _zip_steps(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], stepped1: Stepped[T.Any, T.Any, T.Any], stepped2: Stepped[T.Any, T.Any, T.Any],) -> _C:  #790 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #790 (line in Coconut source)
else:  #790 (line in Coconut source)
    @_coconut_tco  #790 (line in Coconut source)
    @_coconut_match_params('0 func, stepped1, stepped2', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "stepped1": 'Stepped[T.Any, T.Any, T.Any]', "stepped2": 'Stepped[T.Any, T.Any, T.Any]', "return": '_C'})  #791 (line in Coconut source)
    def _zip_steps(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #790 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #790 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #790 (line in Coconut source)

        if TYPE_CHECKING:  #790 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #790 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #790 (line in Coconut source)
        if not _coconut_match_check_12:  #796 (line in Coconut source)
            if TYPE_CHECKING:  #796 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #796 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #796 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #796 (line in Coconut source)
                func = _coconut_sentinel  #796 (line in Coconut source)
                x = _coconut_sentinel  #796 (line in Coconut source)
                y = _coconut_sentinel  #796 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #796 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #796 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1]  #796 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2]  #796 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_53, Finished)) and (_coconut.isinstance(_coconut_match_temp_54, Finished)):  #796 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Finished and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, Finished, 'Finished', 1)  #796 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is Finished and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, Finished, 'Finished', 1)  #796 (line in Coconut source)
                    if (_coconut_match_temp_55 is not None) and (_coconut_match_temp_56 is not None):  #796 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_55[0]  #796 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_56[0]  #796 (line in Coconut source)
                        if not _coconut_match_kwargs:  #796 (line in Coconut source)
                            _coconut_match_check_12 = True  #796 (line in Coconut source)
            if _coconut_match_check_12:  #796 (line in Coconut source)
                func = _coconut_match_set_name_func  #796 (line in Coconut source)
                x = _coconut_match_set_name_x  #796 (line in Coconut source)
                y = _coconut_match_set_name_y  #796 (line in Coconut source)

                return _Return(func(x, y))  #796 (line in Coconut source)

        if not _coconut_match_check_12:  #797 (line in Coconut source)
            if TYPE_CHECKING:  #797 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #797 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #797 (line in Coconut source)
                _coconut_match_set_name_stepped1 = _coconut_sentinel  #797 (line in Coconut source)
                _coconut_match_set_name_stepped2 = _coconut_sentinel  #797 (line in Coconut source)
                func = _coconut_sentinel  #797 (line in Coconut source)
                stepped1 = _coconut_sentinel  #797 (line in Coconut source)
                stepped2 = _coconut_sentinel  #797 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("stepped1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("stepped2" in _coconut_match_kwargs)):  #797 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #797 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("stepped1")  #797 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("stepped2")  #797 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_57  #797 (line in Coconut source)
                _coconut_match_set_name_stepped1 = _coconut_match_temp_58  #797 (line in Coconut source)
                _coconut_match_set_name_stepped2 = _coconut_match_temp_59  #797 (line in Coconut source)
                if not _coconut_match_kwargs:  #797 (line in Coconut source)
                    _coconut_match_check_12 = True  #797 (line in Coconut source)
            if _coconut_match_check_12:  #797 (line in Coconut source)
                func = _coconut_match_set_name_func  #797 (line in Coconut source)
                stepped1 = _coconut_match_set_name_stepped1  #797 (line in Coconut source)
                stepped2 = _coconut_match_set_name_stepped2  #797 (line in Coconut source)

                return _coconut_tail_call_of(_await_with)(lambda x:  #797 (line in Coconut source)
                    ((bind)(_go_on(stepped1, x), (lambda next1: (bind)(_go_on(stepped2, x), (lambda next2: _zip_steps(func, next1, next2)))))))  #798 (line in Coconut source)



        if _coconut_match_check_12 is False:  #790 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zip_steps:', _coconut_match_args, _coconut_match_kwargs)  #790 (line in Coconut source)




def _await_with(func: _coconut.typing.Callable[[Maybe[T.Any]], _C]) -> _C:  #802 (line in Coconut source)
    return _Under(_Await(), _Then(func))  #802 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_await_with)  #802 (line in Coconut source)


if TYPE_CHECKING:  #805 (line in Coconut source)
    @_coconut_tco  #805 (line in Coconut source)
    def _go_on(stepped: Stepped[T.Any, T.Any, T.Any], x: Maybe[T.Any]) -> _C:  #805 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #805 (line in Coconut source)
else:  #805 (line in Coconut source)
    @_coconut_tco  #805 (line in Coconut source)
    @_coconut_match_params('0 stepped, x', {"stepped": 'Stepped[T.Any, T.Any, T.Any]', "x": 'Maybe[T.Any]', "return": '_C'})  #806 (line in Coconut source)
    def _go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #805 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #805 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #805 (line in Coconut source)

        if TYPE_CHECKING:  #805 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #805 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #805 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #805 (line in Coconut source)
        if not _coconut_match_check_13:  #807 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #807 (line in Coconut source)
            if TYPE_CHECKING:  #807 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_sentinel  #807 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #807 (line in Coconut source)
                resume = _coconut_sentinel  #807 (line in Coconut source)
                x = _coconut_sentinel  #807 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #807 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #807 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #807 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Awaited):  #807 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is Awaited and _coconut.len(_coconut_match_temp_60) == 1 else _coconut_match_data_fields(_coconut_match_temp_60, Awaited, 'Awaited', 1)  #807 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_61  #807 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #807 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_62[0]  #807 (line in Coconut source)
                        if not _coconut_match_kwargs:  #807 (line in Coconut source)
                            _coconut_match_check_13 = True  #807 (line in Coconut source)
            if _coconut_match_check_13:  #807 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #807 (line in Coconut source)
                x = _coconut_match_set_name_x  #807 (line in Coconut source)

                return _coconut_tail_call_of(_until_await)(resume(x))  #807 (line in Coconut source)

        if not _coconut_match_check_13:  #808 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #808 (line in Coconut source)
            if TYPE_CHECKING:  #808 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #808 (line in Coconut source)
                _coconut_match_set_name_stepped = _coconut_sentinel  #808 (line in Coconut source)
                stepped = _coconut_sentinel  #808 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("stepped" not in _coconut_match_kwargs):  #808 (line in Coconut source)
                _coconut_match_set_name_stepped = _coconut_match_args[0]  #808 (line in Coconut source)
                if not _coconut_match_kwargs:  #808 (line in Coconut source)
                    _coconut_match_check_13 = True  #808 (line in Coconut source)
            if _coconut_match_check_13:  #808 (line in Coconut source)
                stepped = _coconut_match_set_name_stepped  #808 (line in Coconut source)

                return _Return(stepped)  #808 (line in Coconut source)



        if _coconut_match_check_13 is False:  #805 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _go_on:', _coconut_match_args, _coconut_match_kwargs)  #805 (line in Coconut source)




def _until_await(p: _C) -> _C:  #811 (line in Coconut source)
    """step(p), but yields what p does until it awaits or finishes."""  #812 (line in Coconut source)
    if TYPE_CHECKING:  #814 (line in Coconut source)
        def _coconut_where_passed_on_0(stepped: Stepped[T.Any, T.Any, T.Any]) -> _C:  #814 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #814 (line in Coconut source)
    else:  #814 (line in Coconut source)
        @_coconut_match_params('0 stepped', {"stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": '_C'}, closure={"Stepped": lambda: Stepped, "T": lambda: T, "_C": lambda: _C})  #814 (line in Coconut source)
        def _coconut_where_passed_on_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #814 (line in Coconut source)

            _coconut_match_check_14 = False  # type: _coconut.bool  #814 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #814 (line in Coconut source)

            if TYPE_CHECKING:  #814 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #814 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #814 (line in Coconut source)
            if not _coconut_match_check_14:  #816 (line in Coconut source)
                if TYPE_CHECKING:  #816 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #816 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #816 (line in Coconut source)
                    x = _coconut_sentinel  #816 (line in Coconut source)
                    rest = _coconut_sentinel  #816 (line in Coconut source)
                if _coconut_match_args_len == 1:  #816 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0]  #816 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_63, Yielded):  #816 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is Yielded and _coconut.len(_coconut_match_temp_63) == 2 else _coconut_match_data_fields(_coconut_match_temp_63, Yielded, 'Yielded', 2)  #816 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #816 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_64[0]  #816 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_64[1]  #816 (line in Coconut source)
                            if not _coconut_match_kwargs:  #816 (line in Coconut source)
                                _coconut_match_check_14 = True  #816 (line in Coconut source)
                if _coconut_match_check_14:  #816 (line in Coconut source)
                    x = _coconut_match_set_name_x  #816 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #816 (line in Coconut source)

                    return _Under(_Yield(x), _Then(lambda _: _until_await(rest)))  #816 (line in Coconut source)

            if not _coconut_match_check_14:  #817 (line in Coconut source)
                if TYPE_CHECKING:  #817 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #817 (line in Coconut source)
                    _coconut_match_set_name_stepped = _coconut_sentinel  #817 (line in Coconut source)
                    stepped = _coconut_sentinel  #817 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("stepped" in _coconut_match_kwargs)):  #817 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("stepped")  #817 (line in Coconut source)
                    _coconut_match_set_name_stepped = _coconut_match_temp_65  #817 (line in Coconut source)
                    if not _coconut_match_kwargs:  #817 (line in Coconut source)
                        _coconut_match_check_14 = True  #817 (line in Coconut source)
                if _coconut_match_check_14:  #817 (line in Coconut source)
                    stepped = _coconut_match_set_name_stepped  #817 (line in Coconut source)

                    return _Return(stepped)  #817 (line in Coconut source)



            if _coconut_match_check_14 is False:  #814 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def passed_on:', _coconut_match_args, _coconut_match_kwargs)  #814 (line in Coconut source)




    return _Under(step(p), _Then(_coconut_where_passed_on_0))  #813 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_await)  #811 (line in Coconut source)


_forward: _C = awaitForever(_Yield)  #820 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #820 (line in Coconut source)


_coconut_typevar_O_20 = _coconut.typing.TypeVar("_coconut_typevar_O_20", infer_variance=True)  #823 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #831 (line in Coconut source)
if TYPE_CHECKING:  #823 (line in Coconut source)
    class _coconut_data_fields_ZipSource(_coconut.typing.Tuple['ConduitT[T.Any, _coconut_typevar_O_20, Unit]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_20]):  #823 (line in Coconut source)
        __match_args__ = ('getZipSource',)  #823 (line in Coconut source)
        def __new__(cls, getZipSource: 'ConduitT[T.Any, _coconut_typevar_O_20, Unit]'):  #823 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #823 (line in Coconut source)
        @_coconut.property  #823 (line in Coconut source)
        def getZipSource(self) -> 'ConduitT[T.Any, _coconut_typevar_O_20, Unit]':  #823 (line in Coconut source)
            raise _coconut.NotImplementedError()  #823 (line in Coconut source)
else:  #823 (line in Coconut source)
    class _coconut_data_fields_ZipSource(_coconut.typing.NamedTuple("ZipSource", [("getZipSource", 'ConduitT[T.Any, _coconut_typevar_O_20, Unit]')]), _coconut.typing.Generic[_coconut_typevar_O_20]):  #823 (line in Coconut source)
        __slots__ = ()  #823 (line in Coconut source)
class ZipSource(_coconut_data_fields_ZipSource[_coconut_typevar_O_20], _coconut.typing.Generic[_coconut_typevar_O_20]):  #823 (line in Coconut source)
    """
    newtype ZipSource m o = ZipSource {getZipSource :: ConduitT () o m ()}
    -- an Applicative that combines what sources yield, until one of them ends
    """  #827 (line in Coconut source)
    __slots__ = ()  #823 (line in Coconut source)
    _coconut_is_data = True  #823 (line in Coconut source)
    __match_args__ = ('getZipSource',)  #823 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #823 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #823 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #823 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #823 (line in Coconut source)
    def __eq__(self, other):  #823 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #823 (line in Coconut source)
    def __hash__(self):  #823 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #823 (line in Coconut source)
    if not TYPE_CHECKING:  #823 (line in Coconut source)
        getZipSource: ConduitT[T.Any, _coconut_typevar_O_20, Unit]  #823 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #823 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #823 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #823 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #823 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #823 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getZipSource,) = _coconut.data_field_getters(1)  #823 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #823 (line in Coconut source)

    @staticmethod  #828 (line in Coconut source)
    def __pure__(x: T.Any) -> ZipSource[T.Any]:  #829 (line in Coconut source)
        return ZipSource(forever(_Yield(x)))  #829 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_O_20], _coconut_typevar_B_11]) -> ZipSource[_coconut_typevar_B_11]:  #831 (line in Coconut source)
        return ZipSource(mapOutput(func, self.getZipSource))  #831 (line in Coconut source)


    def __ap__(self, other: ZipSource[T.Any]) -> ZipSource[T.Any]:  #833 (line in Coconut source)
        return ZipSource(zipSourcesApp(self.getZipSource, other.getZipSource))  #834 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getZipSource',))  #834 (line in Coconut source)

_coconut_typevar_I_21 = _coconut.typing.TypeVar("_coconut_typevar_I_21", infer_variance=True)  #837 (line in Coconut source)
_coconut_typevar_R_29 = _coconut.typing.TypeVar("_coconut_typevar_R_29", infer_variance=True)  #837 (line in Coconut source)
_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #846 (line in Coconut source)
if TYPE_CHECKING:  #837 (line in Coconut source)
    class _coconut_data_fields_ZipSink(_coconut.typing.Tuple['ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_21, _coconut_typevar_R_29]):  #837 (line in Coconut source)
        __match_args__ = ('getZipSink',)  #837 (line in Coconut source)
        def __new__(cls, getZipSink: 'ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]'):  #837 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #837 (line in Coconut source)
        @_coconut.property  #837 (line in Coconut source)
        def getZipSink(self) -> 'ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]':  #837 (line in Coconut source)
            raise _coconut.NotImplementedError()  #837 (line in Coconut source)
else:  #837 (line in Coconut source)
    class _coconut_data_fields_ZipSink(_coconut.typing.NamedTuple("ZipSink", [("getZipSink", 'ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]')]), _coconut.typing.Generic[_coconut_typevar_I_21, _coconut_typevar_R_29]):  #837 (line in Coconut source)
        __slots__ = ()  #837 (line in Coconut source)
class ZipSink(_coconut_data_fields_ZipSink[_coconut_typevar_I_21, _coconut_typevar_R_29], _coconut.typing.Generic[_coconut_typevar_I_21, _coconut_typevar_R_29]):  #837 (line in Coconut source)
    """
    newtype ZipSink i m r = ZipSink {getZipSink :: ConduitT i Void m r}
    -- an Applicative that gives the same input to all of the sinks:
    --  ZipSink(sumC).__fmap__(curry(/)) <*> ZipSink(lengthC) is their average
    """  #842 (line in Coconut source)
    __slots__ = ()  #837 (line in Coconut source)
    _coconut_is_data = True  #837 (line in Coconut source)
    __match_args__ = ('getZipSink',)  #837 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #837 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #837 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #837 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #837 (line in Coconut source)
    def __eq__(self, other):  #837 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #837 (line in Coconut source)
    def __hash__(self):  #837 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #837 (line in Coconut source)
    if not TYPE_CHECKING:  #837 (line in Coconut source)
        getZipSink: ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]  #837 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #837 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #837 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #837 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #837 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #837 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getZipSink,) = _coconut.data_field_getters(1)  #837 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #837 (line in Coconut source)

    @staticmethod  #843 (line in Coconut source)
    def __pure__(x: T.Any) -> ZipSink[T.Any, T.Any]:  #844 (line in Coconut source)
        return ZipSink(_Return(x))  #844 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_R_29], _coconut_typevar_S_7]) -> ZipSink[_coconut_typevar_I_21, _coconut_typevar_S_7]:  #846 (line in Coconut source)
        return ZipSink(self.getZipSink.__fmap__(func))  #846 (line in Coconut source)


    def __ap__(self, other: ZipSink[T.Any, T.Any]) -> ZipSink[T.Any, T.Any]:  #848 (line in Coconut source)
        return ZipSink(zipConduitApp(self.getZipSink, other.getZipSink))  #849 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getZipSink',))  #849 (line in Coconut source)

_coconut_typevar_I_22 = _coconut.typing.TypeVar("_coconut_typevar_I_22", infer_variance=True)  #852 (line in Coconut source)
_coconut_typevar_O_21 = _coconut.typing.TypeVar("_coconut_typevar_O_21", infer_variance=True)  #852 (line in Coconut source)
_coconut_typevar_R_30 = _coconut.typing.TypeVar("_coconut_typevar_R_30", infer_variance=True)  #852 (line in Coconut source)
_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #861 (line in Coconut source)
if TYPE_CHECKING:  #852 (line in Coconut source)
    class _coconut_data_fields_ZipConduit(_coconut.typing.Tuple['ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]):  #852 (line in Coconut source)
        __match_args__ = ('getZipConduit',)  #852 (line in Coconut source)
        def __new__(cls, getZipConduit: 'ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]'):  #852 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #852 (line in Coconut source)
        @_coconut.property  #852 (line in Coconut source)
        def getZipConduit(self) -> 'ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]':  #852 (line in Coconut source)
            raise _coconut.NotImplementedError()  #852 (line in Coconut source)
else:  #852 (line in Coconut source)
    class _coconut_data_fields_ZipConduit(_coconut.typing.NamedTuple("ZipConduit", [("getZipConduit", 'ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]')]), _coconut.typing.Generic[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]):  #852 (line in Coconut source)
        __slots__ = ()  #852 (line in Coconut source)
class ZipConduit(_coconut_data_fields_ZipConduit[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30], _coconut.typing.Generic[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]):  #852 (line in Coconut source)
    """
    newtype ZipConduit i o m r = ZipConduit {getZipConduit :: ConduitT i o m r}
    -- an Applicative that gives the same input to all of the conduits, and
    --  yields what all of them do
    """  #857 (line in Coconut source)
    __slots__ = ()  #852 (line in Coconut source)
    _coconut_is_data = True  #852 (line in Coconut source)
    __match_args__ = ('getZipConduit',)  #852 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #852 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #852 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #852 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #852 (line in Coconut source)
    def __eq__(self, other):  #852 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #852 (line in Coconut source)
    def __hash__(self):  #852 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #852 (line in Coconut source)
    if not TYPE_CHECKING:  #852 (line in Coconut source)
        getZipConduit: ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]  #852 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #852 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #852 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #852 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #852 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #852 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getZipConduit,) = _coconut.data_field_getters(1)  #852 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #852 (line in Coconut source)

    @staticmethod  #858 (line in Coconut source)
    def __pure__(x: T.Any) -> ZipConduit[T.Any, T.Any, T.Any]:  #859 (line in Coconut source)
        return ZipConduit(_Return(x))  #859 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_R_30], _coconut_typevar_S_8]) -> ZipConduit[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_S_8]:  #861 (line in Coconut source)
        return ZipConduit(self.getZipConduit.__fmap__(func))  #861 (line in Coconut source)


    def __ap__(self, other: ZipConduit[T.Any, T.Any, T.Any]) -> ZipConduit[T.Any, T.Any, T.Any]:  #863 (line in Coconut source)
        return ZipConduit(zipConduitApp(self.getZipConduit, other.getZipConduit))  #864 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getZipConduit',))  #864 (line in Coconut source)

def sequenceSources(sources: T.Any) -> Source[T.Any]:  #867 (line in Coconut source)
    """
    sequenceSources :: (Traversable f, Monad m) => f (ConduitT () o m ()) -> ConduitT () (f o) m ()
    -- lists (or dicts, etc.) of what each source yields, until one of them ends
    """  #871 (line in Coconut source)
    return ((asTypeOf)(traverse(ZipSource, sources), ZipSource(_done))).getZipSource  #872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceSources)  #867 (line in Coconut source)


def sequenceSinks(sinks: T.Any) -> Sink[T.Any, T.Any]:  #875 (line in Coconut source)
    """
    sequenceSinks :: (Traversable f, Monad m) => f (ConduitT i Void m r) -> ConduitT i Void m (f r)
    -- gives the same input to all of the sinks: sequenceSinks([sumC, lengthC])
    """  #879 (line in Coconut source)
    return ((asTypeOf)(traverse(ZipSink, sinks), ZipSink(_done))).getZipSink  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceSinks)  #875 (line in Coconut source)


def sequenceConduits(conduits: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #883 (line in Coconut source)
    """
    sequenceConduits :: (Traversable f, Monad m) => f (ConduitT i o m r) -> ConduitT i o m (f r)
    -- gives the same input to all of the conduits, and yields what all of
    --  them do
    """  #888 (line in Coconut source)
    return ((asTypeOf)(traverse(ZipConduit, conduits), ZipConduit(_done))).getZipConduit  #889 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceConduits)  #883 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #892 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #892 (line in Coconut source)

@_coconut_tco  #892 (line in Coconut source)
def mergeSource(source: Source[_coconut_typevar_A_13]) -> Conduit[_coconut_typevar_B_12, (_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_B_12])]:  #892 (line in Coconut source)
    """
    mergeSource :: Monad m => ConduitT () i m () -> ConduitT a (i, a) m ()
    -- pairs each input with something from source, until either ends:
    --  mergeSource(yieldMany(count())) numbers them
    """  #897 (line in Coconut source)
    return _coconut_tail_call_of(_await_with)(_coconut_lambda_partial(_maybe_do, lambda x: (bind)(_next_output(source), (lambda output: (  #898 (line in Coconut source)
        _Leftover(x) if (isinstance)(output, Left)  #899 (line in Coconut source)
        else _Under(_Yield((output.x[0], x)), _Then(lambda _: mergeSource(output.x[1]))))))))  #900 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeSource)  #892 (line in Coconut source)


_coconut_typevar_I_23 = _coconut.typing.TypeVar("_coconut_typevar_I_23", infer_variance=True)  #904 (line in Coconut source)

@_coconut_tco  #904 (line in Coconut source)
def passthroughSink(sink: Sink[_coconut_typevar_I_23, T.Any], final: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[_coconut_typevar_I_23, _coconut_typevar_I_23]:  #904 (line in Coconut source)
    """
    passthroughSink :: Monad m => ConduitT i Void m r -> (r -> m ()) -> ConduitT i i m ()
    -- gives everything that passes through to sink as well, and runs final on
    --  its result
    """  #909 (line in Coconut source)
    return _coconut_tail_call_of(_pass_through)(final, nothing, (), sink)  #910 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(passthroughSink)  #904 (line in Coconut source)


def _pass_through(final: _coconut.typing.Callable[[T.Any], T.Any], unsent: Maybe[T.Any], unused: T.Any, sink: _C) -> _C:  #913 (line in Coconut source)
# (an input is only yielded once the sink is done with it, so that the
#  sink gets it even if whatever is downstream never asks for another)
    send = _maybe_do(_Yield, unsent)  #916 (line in Coconut source)

    if TYPE_CHECKING:  #918 (line in Coconut source)
        @_coconut_tco  #918 (line in Coconut source)
        def go_on(stepped: Stepped[T.Any, T.Any, T.Any]) -> _C:  #918 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #918 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(stepped: Stepped[T.Any, T.Any, T.Any]) -> None:  #918 (line in Coconut source)
            if _coconut.isinstance(stepped, Finished) or _coconut.isinstance(stepped, PutBack) or _coconut.isinstance(stepped, Awaited) or _coconut.isinstance(stepped, Yielded):  #918 (line in Coconut source)
                pass  #918 (line in Coconut source)
            else:  #918 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #918 (line in Coconut source)

    else:  #918 (line in Coconut source)
        @_coconut_tco  #918 (line in Coconut source)
        @_coconut_match_params('1 stepped', {"stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": '_C'}, closure={"Stepped": lambda: Stepped, "T": lambda: T, "_C": lambda: _C})  #919 (line in Coconut source)
        def go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #918 (line in Coconut source)

            _coconut_match_check_15 = False  # type: _coconut.bool  #918 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #918 (line in Coconut source)

            if TYPE_CHECKING:  #918 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #918 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #918 (line in Coconut source)
            if not _coconut_match_check_15:  #920 (line in Coconut source)
                if TYPE_CHECKING:  #920 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_sentinel  #920 (line in Coconut source)
                    result = _coconut_sentinel  #920 (line in Coconut source)
                if _coconut_match_args_len == 1:  #920 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[0]  #920 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_66, Finished):  #920 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is Finished and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, Finished, 'Finished', 1)  #920 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #920 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_67[0]  #920 (line in Coconut source)
                            if not _coconut_match_kwargs:  #920 (line in Coconut source)
                                _coconut_match_check_15 = True  #920 (line in Coconut source)
                if _coconut_match_check_15:  #920 (line in Coconut source)
                    result = _coconut_match_set_name_result  #920 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(send, (lambda _: (bind)(_Action(final(result)), const(_forward))))  #920 (line in Coconut source)

            if not _coconut_match_check_15:  #921 (line in Coconut source)
                if TYPE_CHECKING:  #921 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #921 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #921 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #921 (line in Coconut source)
                    x = _coconut_sentinel  #921 (line in Coconut source)
                    rest = _coconut_sentinel  #921 (line in Coconut source)
                if _coconut_match_args_len == 1:  #921 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #921 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, PutBack):  #921 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is PutBack and _coconut.len(_coconut_match_temp_68) == 2 else _coconut_match_data_fields(_coconut_match_temp_68, PutBack, 'PutBack', 2)  #921 (line in Coconut source)
                        if _coconut_match_temp_69 is not None:  #921 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_69[0]  #921 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_69[1]  #921 (line in Coconut source)
                            if not _coconut_match_kwargs:  #921 (line in Coconut source)
                                _coconut_match_check_15 = True  #921 (line in Coconut source)
                if _coconut_match_check_15:  #921 (line in Coconut source)
                    x = _coconut_match_set_name_x  #921 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #921 (line in Coconut source)

                    return _coconut_tail_call_of(_pass_through)(final, unsent, (x, unused), rest)  #921 (line in Coconut source)

            if not _coconut_match_check_15:  #922 (line in Coconut source)
                if TYPE_CHECKING:  #922 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #922 (line in Coconut source)
                    _coconut_match_set_name_resume = _coconut_sentinel  #922 (line in Coconut source)
                    resume = _coconut_sentinel  #922 (line in Coconut source)
                if _coconut_match_args_len == 1:  #922 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[0]  #922 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_70, Awaited):  #922 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is Awaited and _coconut.len(_coconut_match_temp_70) == 1 else _coconut_match_data_fields(_coconut_match_temp_70, Awaited, 'Awaited', 1)  #922 (line in Coconut source)
                        if _coconut_match_temp_71 is not None:  #922 (line in Coconut source)
                            _coconut_match_set_name_resume = _coconut_match_temp_71[0]  #922 (line in Coconut source)
                            if not _coconut_match_kwargs:  #922 (line in Coconut source)
                                _coconut_match_check_15 = True  #922 (line in Coconut source)
                if _coconut_match_check_15:  #922 (line in Coconut source)
                    resume = _coconut_match_set_name_resume  #922 (line in Coconut source)
                    if unused:  #922 (line in Coconut source)

                        return _coconut_tail_call_of(_pass_through)(final, unsent, unused[1], resume(Just(unused[0])))  #922 (line in Coconut source)
                    else:  #922 (line in Coconut source)
                        _coconut_match_check_15 = False  #922 (line in Coconut source)

            if not _coconut_match_check_15:  #923 (line in Coconut source)
                if TYPE_CHECKING:  #923 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #923 (line in Coconut source)
                    _coconut_match_set_name_resume = _coconut_sentinel  #923 (line in Coconut source)
                    resume = _coconut_sentinel  #923 (line in Coconut source)
                if _coconut_match_args_len == 1:  #923 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[0]  #923 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_72, Awaited):  #923 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_temp_72 if _coconut_type(_coconut_match_temp_72) is Awaited and _coconut.len(_coconut_match_temp_72) == 1 else _coconut_match_data_fields(_coconut_match_temp_72, Awaited, 'Awaited', 1)  #923 (line in Coconut source)
                        if _coconut_match_temp_73 is not None:  #923 (line in Coconut source)
                            _coconut_match_set_name_resume = _coconut_match_temp_73[0]  #923 (line in Coconut source)
                            if not _coconut_match_kwargs:  #923 (line in Coconut source)
                                _coconut_match_check_15 = True  #923 (line in Coconut source)
                if _coconut_match_check_15:  #923 (line in Coconut source)
                    resume = _coconut_match_set_name_resume  #923 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(send, (lambda _: _await_with(lambda x: _pass_through(final, x, (), resume(x)))))  #923 (line in Coconut source)

            if not _coconut_match_check_15:  #924 (line in Coconut source)
                if TYPE_CHECKING:  #924 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #924 (line in Coconut source)
                if _coconut_match_args_len == 1:  #924 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[0]  #924 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_74, Yielded):  #924 (line in Coconut source)
                        _coconut_match_temp_75 = _coconut_match_temp_74 if _coconut_type(_coconut_match_temp_74) is Yielded and _coconut.len(_coconut_match_temp_74) == 2 else _coconut_match_data_fields(_coconut_match_temp_74, Yielded, 'Yielded', 2)  #924 (line in Coconut source)
                        if _coconut_match_temp_75 is not None:  #924 (line in Coconut source)
                            if not _coconut_match_kwargs:  #924 (line in Coconut source)
                                _coconut_match_check_15 = True  #924 (line in Coconut source)
                if _coconut_match_check_15:  #924 (line in Coconut source)

                    raise TypeError("passthroughSink: the sink yields")  #925 (line in Coconut source)


            if _coconut_match_check_15 is False:  #918 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on:', _coconut_match_args, _coconut_match_kwargs)  #918 (line in Coconut source)




    return _Under(step(sink), _Then(go_on))  #927 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pass_through)  #913 (line in Coconut source)


@_coconut_tco  #930 (line in Coconut source)
def sourceToList(source: Source[T.Any]) -> T.Any:  #930 (line in Coconut source)
    """
    sourceToList :: Monad m => ConduitT () a m () -> m [a]
    """  #933 (line in Coconut source)
    return _coconut_tail_call_of(runConduit(_collect(source, ())).__fmap__)(lambda xs: list(reversed(_cells(xs))))  #934 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceToList)  #930 (line in Coconut source)


@_coconut_tco  #937 (line in Coconut source)
def _collect(source: _C, collected: T.Any) -> _C:  #937 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_next_output(source), (lambda output: (  #938 (line in Coconut source)
        _Return(collected) if (isinstance)(output, Left) else _collect(output.x[1], (output.x[0], collected)))))  #939 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #937 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #943 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #952 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Flush: 'Flush[_coconut.typing.Any]'  #943 (line in Coconut source)
class _coconut_union_Flush(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_14]):  #943 (line in Coconut source)
    """
    data Flush a = Chunk a | Flush
    -- for streams where something can ask for everything so far to be sent on
    """  #947 (line in Coconut source)
    __slots__ = ()  #943 (line in Coconut source)
    if TYPE_CHECKING:  #943 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Flush[_coconut.typing.Any]], ...]]'  #943 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Flush[_coconut.typing.Any]]]'  #943 (line in Coconut source)
    else:  #943 (line in Coconut source)
        _coconut_union_variants = ('Chunk', 'Flush_')  #943 (line in Coconut source)

    if TYPE_CHECKING:  #952 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Chunk[_coconut_typevar_A_14], Flush_[_coconut_typevar_A_14]], func: _coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_B_13]) -> Flush[_coconut_typevar_B_13]:  # pyright: ignore[reportGeneralTypeIssues]  #952 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #952 (line in Coconut source)
    else:  #952 (line in Coconut source)
        @_coconut_match_params('0 self, func')  #952 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #952 (line in Coconut source)

            _coconut_match_check_16 = False  # type: _coconut.bool  #952 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #952 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #952 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #952 (line in Coconut source)
            if TYPE_CHECKING:  #952 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #952 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #952 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #952 (line in Coconut source)
            if not _coconut_match_check_16:  #954 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #954 (line in Coconut source)
                if TYPE_CHECKING:  #954 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #954 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #954 (line in Coconut source)
                    x = _coconut_sentinel  #954 (line in Coconut source)
                    func = _coconut_sentinel  #954 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #954 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[0]  #954 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #954 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_76, Chunk):  #954 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is Chunk and _coconut.len(_coconut_match_temp_76) == 1 else _coconut_match_data_fields(_coconut_match_temp_76, Chunk, 'Chunk', 1)  #954 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_77  #954 (line in Coconut source)
                        if _coconut_match_temp_78 is not None:  #954 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_78[0]  #954 (line in Coconut source)
                            if not _coconut_match_kwargs:  #954 (line in Coconut source)
                                _coconut_match_check_16 = True  #954 (line in Coconut source)
                if _coconut_match_check_16:  #954 (line in Coconut source)
                    x = _coconut_match_set_name_x  #954 (line in Coconut source)
                    func = _coconut_match_set_name_func  #954 (line in Coconut source)

                    return Chunk(func(x))  #954 (line in Coconut source)

            if not _coconut_match_check_16:  #955 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #955 (line in Coconut source)
                if TYPE_CHECKING:  #955 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #955 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #955 (line in Coconut source)
                    self = _coconut_sentinel  #955 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #955 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #955 (line in Coconut source)
                    if not _coconut_match_kwargs:  #955 (line in Coconut source)
                        _coconut_match_check_16 = True  #955 (line in Coconut source)
                if _coconut_match_check_16:  #955 (line in Coconut source)
                    self = _coconut_match_set_name_self  #955 (line in Coconut source)

                    return self  #955 (line in Coconut source)


            if _coconut_match_check_16 is False:  #952 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args, _coconut_match_kwargs)  #952 (line in Coconut source)




    def __show__(self: _coconut.typing.Union[Chunk[_coconut_typevar_A_14], Flush_[_coconut_typevar_A_14]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #957 (line in Coconut source)
        return "Flush" if (isinstance)(self, Flush_) else f"Chunk {showsPrec(11, self[0])('')}"  #957 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #943 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Flush'))(_coconut_union_Flush)  #943 (line in Coconut source)
if TYPE_CHECKING:  #948 (line in Coconut source)
    class _coconut_data_fields_Chunk(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_14]):  #948 (line in Coconut source)
        __match_args__ = ('x',)  #948 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> 'Chunk[_coconut.typing.Any]':  #948 (line in Coconut source)
            raise _coconut.NotImplementedError()  #948 (line in Coconut source)
        @_coconut.property  #948 (line in Coconut source)
        def x(self) -> 'T.Any':  #948 (line in Coconut source)
            raise _coconut.NotImplementedError()  #948 (line in Coconut source)
else:  #948 (line in Coconut source)
    class _coconut_data_fields_Chunk(_coconut.typing.NamedTuple("Chunk", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_14]):  #948 (line in Coconut source)
        __slots__ = ()  #948 (line in Coconut source)
class Chunk(_coconut_union_Flush[_coconut_typevar_A_14], _coconut_data_fields_Chunk[_coconut_typevar_A_14], _coconut.union_variant):  #948 (line in Coconut source)
    __slots__ = ()  #948 (line in Coconut source)
    _coconut_is_data = True  #948 (line in Coconut source)
    __match_args__ = ('x',)  #948 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #948 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #948 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #948 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #948 (line in Coconut source)
    def __eq__(self, other):  #948 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #948 (line in Coconut source)
    def __hash__(self):  #948 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #948 (line in Coconut source)
    if not TYPE_CHECKING:  #948 (line in Coconut source)
        x: T.Any  #948 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #948 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #948 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #948 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #948 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #948 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #948 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #948 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #948 (line in Coconut source)
class Flush_(_coconut_union_Flush[_coconut_typevar_A_14], _coconut.collections.namedtuple("Flush_", ()), _coconut.union_variant):  #949 (line in Coconut source)
    __slots__ = ()  #949 (line in Coconut source)
    _coconut_is_data = True  #949 (line in Coconut source)
    __match_args__ = ()  #949 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #949 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #949 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #949 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #949 (line in Coconut source)
    def __eq__(self, other):  #949 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #949 (line in Coconut source)
    def __hash__(self):  #949 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #949 (line in Coconut source)
    if not TYPE_CHECKING:  #949 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #949 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #949 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #949 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #949 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #949 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #949 (line in Coconut source)


if TYPE_CHECKING:  #943 (line in Coconut source)
    Flush = _coconut.typing.Union[Chunk[_coconut_typevar_A_14], Flush_[_coconut_typevar_A_14]]  #943 (line in Coconut source)
else:  #943 (line in Coconut source)
    _coconut_union_Flush.__union_variants__ = (Chunk, Flush_)  #943 (line in Coconut source)
    _coconut_union_Flush.__union__ = _coconut_union_Flush  #943 (line in Coconut source)
    Flush = _coconut_union_Flush  #943 (line in Coconut source)

__all__ = [  #960 (line in Coconut source)
    "ConduitM",  #961 (line in Coconut source)
    "Source",  #962 (line in Coconut source)
    "Conduit",  #963 (line in Coconut source)
    "Sink",  #964 (line in Coconut source)
    "Producer",  #965 (line in Coconut source)
    "Consumer",  #966 (line in Coconut source)
    "lift",  #967 (line in Coconut source)
    "liftIO",  #968 (line in Coconut source)
    "Finished",  #969 (line in Coconut source)
    "Awaited",  #970 (line in Coconut source)
    "Yielded",  #971 (line in Coconut source)
    "PutBack",  #972 (line in Coconut source)
    "Chunk",  #973 (line in Coconut source)
    "Flush_",  #974 (line in Coconut source)
    "await_",  #975 (line in Coconut source)
    "leftover",  #976 (line in Coconut source)
    "ConduitT",  #977 (line in Coconut source)
    "Stepped",  #978 (line in Coconut source)
    "asConduit",  #979 (line in Coconut source)
    "runConduit",  #980 (line in Coconut source)
    "runConduitPure",  #981 (line in Coconut source)
    "runConduitRes",  #982 (line in Coconut source)
    "step",  #983 (line in Coconut source)
    "through",  #984 (line in Coconut source)
    "proceed",  #985 (line in Coconut source)
    "yield_",  #986 (line in Coconut source)
    "yieldM",  #987 (line in Coconut source)
    "awaitForever",  #988 (line in Coconut source)
    "toProducer",  #989 (line in Coconut source)
    "toConsumer",  #990 (line in Coconut source)
    "bracketP",  #991 (line in Coconut source)
    "fuse",  #992 (line in Coconut source)
    "connect",  #993 (line in Coconut source)
    "fuseBothMaybe",  #994 (line in Coconut source)
    "fuseBoth",  #995 (line in Coconut source)
    "fuseUpstream",  #996 (line in Coconut source)
    "fuseReturnLeftovers",  #997 (line in Coconut source)
    "fuseLeftovers",  #998 (line in Coconut source)
    "SealedConduitT",  #999 (line in Coconut source)
    "sealConduitT",  #1000 (line in Coconut source)
    "unsealConduitT",  #1001 (line in Coconut source)
    "connectResumeConduit",  #1002 (line in Coconut source)
    "connectResume",  #1003 (line in Coconut source)
    "unconsM",  #1004 (line in Coconut source)
    "unconsEitherM",  #1005 (line in Coconut source)
    "transPipe",  #1006 (line in Coconut source)
    "mapOutput",  #1007 (line in Coconut source)
    "mapOutputMaybe",  #1008 (line in Coconut source)
    "mapInput",  #1009 (line in Coconut source)
    "mapInputM",  #1010 (line in Coconut source)
    "catchC",  #1011 (line in Coconut source)
    "handleC",  #1012 (line in Coconut source)
    "tryC",  #1013 (line in Coconut source)
    "zipSources",  #1014 (line in Coconut source)
    "zipSourcesApp",  #1015 (line in Coconut source)
    "zipConduitApp",  #1016 (line in Coconut source)
    "zipSinks",  #1017 (line in Coconut source)
    "ZipSource",  #1018 (line in Coconut source)
    "ZipSink",  #1019 (line in Coconut source)
    "ZipConduit",  #1020 (line in Coconut source)
    "sequenceSources",  #1021 (line in Coconut source)
    "sequenceSinks",  #1022 (line in Coconut source)
    "sequenceConduits",  #1023 (line in Coconut source)
    "mergeSource",  #1024 (line in Coconut source)
    "passthroughSink",  #1025 (line in Coconut source)
    "sourceToList",  #1026 (line in Coconut source)
    "Flush", "_coconut_op_U2e_U7c", "_coconut_op_U3d_U24_U3d", "_coconut_op_U24_U3d", "_coconut_op_U3d_U24", "_coconut_op_U24_U24", "_coconut_op_U24_U24_U2b", "_coconut_op_U24_U24_U2b_U2b", "_coconut_op_U3d_U24_U24_U2b_U2b", "_coconut_op_U24_U24_U2b_U2d", "_coconut_op_U24_U3d_U2b", "_coconut_op_U3d_U24_U24_U2b", "_coconut_op_U3d_U24_U24_U2b_U2d"]  #1027 (line in Coconut source)
