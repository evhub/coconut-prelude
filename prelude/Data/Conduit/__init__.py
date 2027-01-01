#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x293be361

# Compiled with Coconut version 3.4.0-post_dev142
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
    # an IO action that prints (0,1) and then (2,3)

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



if TYPE_CHECKING:  #40 (line in Coconut source)
    import typing as T  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    try:  #40 (line in Coconut source)
        T = _coconut.typing  #40 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #40 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #40 (line in Coconut source)
from copy import copy as _copy  #41 (line in Coconut source)
from itertools import tee as _tee  #42 (line in Coconut source)

from prelude.base.classes import fmap  #44 (line in Coconut source)
from prelude.base.classes import Monadic  #44 (line in Coconut source)
from prelude.base.classes import pure  #44 (line in Coconut source)
from prelude.base.classes import bind  #44 (line in Coconut source)
from prelude.base.classes import asTypeOf  #44 (line in Coconut source)
from prelude.base.classes import Pure  #44 (line in Coconut source)
from prelude.base.classes import liftIO  #44 (line in Coconut source)
from prelude.base.classes import lift  #44 (line in Coconut source)
from prelude.base.foldable import traverse  #54 (line in Coconut source)
from prelude.base.show import showsPrec  #55 (line in Coconut source)
from prelude.base.types import Unit  #56 (line in Coconut source)
from prelude.base.types import Maybe  #56 (line in Coconut source)
from prelude.base.types import Just  #56 (line in Coconut source)
from prelude.base.types import Nothing  #56 (line in Coconut source)
from prelude.base.types import nothing  #56 (line in Coconut source)
from prelude.base.types import Either  #56 (line in Coconut source)
from prelude.base.types import Left  #56 (line in Coconut source)
from prelude.base.types import Right  #56 (line in Coconut source)
from prelude.Control.Exception import _handled_type  #57 (line in Coconut source)
from prelude.Control.Monad.Catch import ThrowM  #58 (line in Coconut source)
from prelude.Control.Monad.Catch import _catch_type  #58 (line in Coconut source)
from prelude.Control.Monad import forever  #59 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import allocate  #60 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import release  #60 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  #60 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #61 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #61 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #103 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #115 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_ConduitT: 'ConduitT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]'  #64 (line in Coconut source)
class _coconut_union_ConduitT(_coconut.union_base, Monadic[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #64 (line in Coconut source)
    """
    data ConduitT i o m r
    -- awaits Is, yields Os, and returns an R: a Monad, MonadTrans, MonadIO,
    --  MonadFail (in the inner monad), and Monoid (one after the other). Build
    --  one from await_, yield_, leftover, lift, and the functions below.
    """  #70 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    if TYPE_CHECKING:  #64 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ConduitT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #64 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ConduitT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #64 (line in Coconut source)
    else:  #64 (line in Coconut source)
        _coconut_union_variants = ('_Return', '_Action', '_Await', '_Yield', '_Leftover', '_Under', '_Resume')  #64 (line in Coconut source)

    @staticmethod  #80 (line in Coconut source)
    def __pure__(x: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #81 (line in Coconut source)
        return _Return(x)  #81 (line in Coconut source)


    @staticmethod  #83 (line in Coconut source)
    def __lift__(m: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #84 (line in Coconut source)
        return _Action(m)  #84 (line in Coconut source)


    @staticmethod  #86 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #87 (line in Coconut source)
        return _Action(liftIO(io))  #87 (line in Coconut source)


    @staticmethod  #89 (line in Coconut source)
    def __fail__(msg: str) -> ConduitT[T.Any, T.Any, T.Any]:  #90 (line in Coconut source)
        from prelude.base.classes import fail  #91 (line in Coconut source)
        return _Action(fail(msg))  #92 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_S_0]) -> ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_S_0]:  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
        return _Under(  #94 (line in Coconut source)
            self, _Then(_coconut_base_compose(func, (_Return, 0, False))))  #95 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], ConduitT[T.Any, T.Any, _coconut_typevar_S_1]]) -> ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_S_1]:  # pyright: ignore[reportGeneralTypeIssues]  #98 (line in Coconut source)
        return _Under(self, _Then(func))  #101 (line in Coconut source)


    def __mappend__(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]], other: ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_S_2]) -> ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_S_2]:  # pyright: ignore[reportGeneralTypeIssues]  #103 (line in Coconut source)
        return _Under(  #103 (line in Coconut source)
            self, _Then(const(other)))  #104 (line in Coconut source)


    @staticmethod  #107 (line in Coconut source)
    def __mempty__() -> ConduitT[T.Any, T.Any, Unit]:  #108 (line in Coconut source)
        return _Return(())  #108 (line in Coconut source)


    @_coconut_tco  #110 (line in Coconut source)
    def __hoist__(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]], nat: _coconut.typing.Callable[[T.Any], T.Any]) -> ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
        return _coconut_tail_call_of(transPipe)(nat, self)  #113 (line in Coconut source)


    def after(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]], source: ConduitT[_coconut_typevar_X_0, _coconut_typevar_I_0, _coconut_typevar_S_3]) -> ConduitT[_coconut_typevar_X_0, _coconut_typevar_O_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #115 (line in Coconut source)
        """p.after(source) = source .| p"""  #116 (line in Coconut source)
        return _Under(self, _Fused(source, (), nothing, None))  #117 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #119 (line in Coconut source)
        return "<ConduitT>"  #119 (line in Coconut source)


    # The context that a conduit runs in is a linked list of frames, innermost
    #  first, as in Pipes. An await, a yield, or a leftover looks outwards for the
    #  first frame that handles it, capturing the frames that it passes, and
    #  _Resume puts those back when there's something to go on with.



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #64 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ConduitT = _coconut.class_named(_coconut_py_str('ConduitT'))(_coconut_union_ConduitT)  #64 (line in Coconut source)
if TYPE_CHECKING:  #71 (line in Coconut source)
    class _coconut_data_fields__Return(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #71 (line in Coconut source)
        __match_args__ = ('x',)  #71 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Return[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
        @_coconut.property  #71 (line in Coconut source)
        def x(self) -> 'T.Any':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    class _coconut_data_fields__Return(_coconut.NamedTuple("_Return", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #71 (line in Coconut source)
        __slots__ = ()  #71 (line in Coconut source)
class _Return(_coconut_union_ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut_data_fields__Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('x',)  #71 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        x: T.Any  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #71 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #71 (line in Coconut source)
        __iter_getitem__ = None  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #71 (line in Coconut source)
if TYPE_CHECKING:  #72 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #72 (line in Coconut source)
        __match_args__ = ('m',)  #72 (line in Coconut source)
        def __new__(cls, m: 'T.Any') -> '_Action[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #72 (line in Coconut source)
            raise _coconut.NotImplementedError()  #72 (line in Coconut source)
        @_coconut.property  #72 (line in Coconut source)
        def m(self) -> 'T.Any':  #72 (line in Coconut source)
            raise _coconut.NotImplementedError()  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.NamedTuple("_Action", [("m", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #72 (line in Coconut source)
        __slots__ = ()  #72 (line in Coconut source)
class _Action(_coconut_union_ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut_data_fields__Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('m',)  #72 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #72 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #72 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        m: T.Any  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #72 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #72 (line in Coconut source)
        __iter_getitem__ = None  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #72 (line in Coconut source)
class _Await(_coconut_union_ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut.collections.namedtuple("_Await", ()), _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #73 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #73 (line in Coconut source)
        __iter_getitem__ = None  #73 (line in Coconut source)

if TYPE_CHECKING:  #74 (line in Coconut source)
    class _coconut_data_fields__Yield(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #74 (line in Coconut source)
        __match_args__ = ('x',)  #74 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Yield[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #74 (line in Coconut source)
            raise _coconut.NotImplementedError()  #74 (line in Coconut source)
        @_coconut.property  #74 (line in Coconut source)
        def x(self) -> 'T.Any':  #74 (line in Coconut source)
            raise _coconut.NotImplementedError()  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    class _coconut_data_fields__Yield(_coconut.NamedTuple("_Yield", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #74 (line in Coconut source)
        __slots__ = ()  #74 (line in Coconut source)
class _Yield(_coconut_union_ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut_data_fields__Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('x',)  #74 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #74 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #74 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        x: T.Any  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #74 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #74 (line in Coconut source)
        __iter_getitem__ = None  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #74 (line in Coconut source)
if TYPE_CHECKING:  #75 (line in Coconut source)
    class _coconut_data_fields__Leftover(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #75 (line in Coconut source)
        __match_args__ = ('x',)  #75 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Leftover[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
        @_coconut.property  #75 (line in Coconut source)
        def x(self) -> 'T.Any':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    class _coconut_data_fields__Leftover(_coconut.NamedTuple("_Leftover", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #75 (line in Coconut source)
        __slots__ = ()  #75 (line in Coconut source)
class _Leftover(_coconut_union_ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut_data_fields__Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('x',)  #75 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        x: T.Any  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #75 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #75 (line in Coconut source)
        __iter_getitem__ = None  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #75 (line in Coconut source)
if TYPE_CHECKING:  #76 (line in Coconut source)
    class _coconut_data_fields__Under(_coconut.typing.Tuple['T.Any', '_Frame'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #76 (line in Coconut source)
        __match_args__ = ('p', 'frame')  #76 (line in Coconut source)
        def __new__(cls, p: 'T.Any', frame: '_Frame') -> '_Under[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def p(self) -> 'T.Any':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def frame(self) -> '_Frame':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    class _coconut_data_fields__Under(_coconut.NamedTuple("_Under", [("p", 'T.Any'), ("frame", '_Frame')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #76 (line in Coconut source)
        __slots__ = ()  #76 (line in Coconut source)
class _Under(_coconut_union_ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut_data_fields__Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('p', 'frame')  #76 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        p: T.Any  #76 (line in Coconut source)
        frame: _Frame  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, frame,) = _coconut.data_field_getters(2)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #76 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #76 (line in Coconut source)
        __iter_getitem__ = None  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'frame'))  #76 (line in Coconut source)
if TYPE_CHECKING:  #77 (line in Coconut source)
    class _coconut_data_fields__Resume(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #77 (line in Coconut source)
        __match_args__ = ('captured', 'x')  #77 (line in Coconut source)
        def __new__(cls, captured: 'T.Any', x: 'T.Any') -> '_Resume[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def captured(self) -> 'T.Any':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def x(self) -> 'T.Any':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    class _coconut_data_fields__Resume(_coconut.NamedTuple("_Resume", [("captured", 'T.Any'), ("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]):  #77 (line in Coconut source)
        __slots__ = ()  #77 (line in Coconut source)
class _Resume(_coconut_union_ConduitT[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut_data_fields__Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('captured', 'x')  #77 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        captured: T.Any  #77 (line in Coconut source)
        x: T.Any  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captured, x,) = _coconut.data_field_getters(2)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #77 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #77 (line in Coconut source)
        __iter_getitem__ = None  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captured', 'x'))  #77 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    ConduitT: _coconut.typing.TypeAlias = _coconut.typing.Union[_Return[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Action[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Await[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Yield[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Leftover[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Under[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_R_0]]  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    _coconut_union_ConduitT.__union_variants__ = (_Return, _Action, _Await, _Yield, _Leftover, _Under, _Resume)  #64 (line in Coconut source)
    _coconut_union_ConduitT.__union__ = _coconut_union_ConduitT  #64 (line in Coconut source)
    ConduitT = _coconut_union_ConduitT  #64 (line in Coconut source)

class _coconut_union__Frame(_coconut.union_base):  #128 (line in Coconut source)
    """What to do with the result, awaits, yields, or leftovers of a conduit."""  #129 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    if TYPE_CHECKING:  #128 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Then], _coconut.typing.Type[_Fused], _coconut.typing.Type[_Waiting], _coconut.typing.Type[_For], _coconut.typing.Type[_Feed], _coconut.typing.Type[_Step]], ...]]'  #128 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #128 (line in Coconut source)
    else:  #128 (line in Coconut source)
        _coconut_union_variants = ('_Then', '_Fused', '_Waiting', '_For', '_Feed', '_Step')  #128 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Frame = _coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #128 (line in Coconut source)
class _Then(_coconut_union__Frame, _coconut.NamedTuple("_Then", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('func',)  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #130 (line in Coconut source)

# around what's downstream, with what's upstream (which has ended if ended is
#  Just its result), a linked list of the inputs that were put back, and
#  what to do with all of that at the end if it isn't None
class _Fused(_coconut_union__Frame, _coconut.NamedTuple("_Fused", [("source", 'T.Any'), ("leftovers", 'T.Any'), ("ended", 'Maybe[T.Any]'), ("finish", 'T.Any')]), _coconut.union_variant):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('source', 'leftovers', 'ended', 'finish')  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        source: T.Any  #135 (line in Coconut source)
        leftovers: T.Any  #135 (line in Coconut source)
        ended: Maybe[T.Any]  #135 (line in Coconut source)
        finish: T.Any  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source, leftovers, ended, finish,) = _coconut.data_field_getters(4)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source', 'leftovers', 'ended', 'finish'))  #135 (line in Coconut source)
# around what's upstream, with the frames of the await that's waiting for it
class _Waiting(_coconut_union__Frame, _coconut.NamedTuple("_Waiting", [("captured", 'T.Any'), ("finish", 'T.Any')]), _coconut.union_variant):  #137 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('captured', 'finish')  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        captured: T.Any  #137 (line in Coconut source)
        finish: T.Any  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captured, finish,) = _coconut.data_field_getters(2)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captured', 'finish'))  #137 (line in Coconut source)

# replaces yields, or awaits and leftovers
class _For(_coconut_union__Frame, _coconut.NamedTuple("_For", [("body", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #140 (line in Coconut source)
    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('body',)  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        body: _coconut.typing.Callable[[T.Any], T.Any]  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #140 (line in Coconut source)
class _Feed(_coconut_union__Frame, _coconut.NamedTuple("_Feed", [("source", 'T.Any'), ("back", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #141 (line in Coconut source)
    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ('source', 'back')  #141 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        source: T.Any  #141 (line in Coconut source)
        back: _coconut.typing.Callable[[T.Any], T.Any]  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source, back,) = _coconut.data_field_getters(2)  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source', 'back'))  #141 (line in Coconut source)

# stops at whatever happens first
class _Step(_coconut_union__Frame, _coconut.collections.namedtuple("_Step", ()), _coconut.union_variant):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ()  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)



if TYPE_CHECKING:  #128 (line in Coconut source)
    _Frame: _coconut.typing.TypeAlias = _Then | _Fused | _Waiting | _For | _Feed | _Step  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_Then, _Fused, _Waiting, _For, _Feed, _Step)  #128 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #128 (line in Coconut source)
    _Frame = _coconut_union__Frame  #128 (line in Coconut source)

_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #147 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #147 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #147 (line in Coconut source)
if TYPE_CHECKING:  #147 (line in Coconut source)
    class _coconut_type_first_Stepped(_coconut.type_first['Stepped']): pass  # pyright: ignore[reportMissingTypeArgument]  #147 (line in Coconut source)
class _coconut_union_Stepped(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #147 (line in Coconut source)
    """
    How far a conduit got before it did something (what step returns): it
    finished with a result, awaited, yielded x, or put x back; the last three
    come with how to go on from there.
    """  #152 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    if TYPE_CHECKING:  #147 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Stepped[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #147 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Stepped[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #147 (line in Coconut source)
    else:  #147 (line in Coconut source)
        _coconut_union_variants = ('Finished', 'Awaited', 'Yielded', 'PutBack')  #147 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Stepped = _coconut.class_named(_coconut_py_str('Stepped'))(_coconut_union_Stepped)  #147 (line in Coconut source)
if TYPE_CHECKING:  #153 (line in Coconut source)
    class _coconut_data_tuple_Finished(_coconut.typing.Tuple['_coconut_typevar_R_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #153 (line in Coconut source)
        pass  #153 (line in Coconut source)
    class _coconut_data_fields_Finished(_coconut_type_first_Stepped, _coconut_data_tuple_Finished[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #153 (line in Coconut source)
        __match_args__ = ('result',)  #153 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_R_1') -> 'Finished[_coconut.typing.Any, _coconut.typing.Any, _coconut_typevar_R_1]':  #153 (line in Coconut source)
            raise _coconut.NotImplementedError()  #153 (line in Coconut source)
        @_coconut.property  #153 (line in Coconut source)
        def result(self) -> '_coconut_typevar_R_1':  #153 (line in Coconut source)
            raise _coconut.NotImplementedError()  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    class _coconut_data_fields_Finished(_coconut.NamedTuple("Finished", [("result", '_coconut_typevar_R_1')]), _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #153 (line in Coconut source)
        __slots__ = ()  #153 (line in Coconut source)
class Finished(_coconut_union_Stepped[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut_data_fields_Finished[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('result',)  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        result: _coconut_typevar_R_1  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #153 (line in Coconut source)
if TYPE_CHECKING:  #154 (line in Coconut source)
    class _coconut_data_tuple_Awaited(_coconut.typing.Tuple['_coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #154 (line in Coconut source)
        pass  #154 (line in Coconut source)
    class _coconut_data_fields_Awaited(_coconut_type_first_Stepped, _coconut_data_tuple_Awaited[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #154 (line in Coconut source)
        __match_args__ = ('resume',)  #154 (line in Coconut source)
        def __new__(cls, resume: '_coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]'):  #154 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #154 (line in Coconut source)
        @_coconut.property  #154 (line in Coconut source)
        def resume(self) -> '_coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]':  #154 (line in Coconut source)
            raise _coconut.NotImplementedError()  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    class _coconut_data_fields_Awaited(_coconut.NamedTuple("Awaited", [("resume", '_coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]')]), _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #154 (line in Coconut source)
        __slots__ = ()  #154 (line in Coconut source)
class Awaited(_coconut_union_Stepped[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut_data_fields_Awaited[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('resume',)  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        resume: _coconut.typing.Callable[[Maybe[_coconut_typevar_I_1]], ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (resume,) = _coconut.data_field_getters(1)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('resume',))  #154 (line in Coconut source)
if TYPE_CHECKING:  #155 (line in Coconut source)
    class _coconut_data_tuple_Yielded(_coconut.typing.Tuple['_coconut_typevar_O_1', 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #155 (line in Coconut source)
        pass  #155 (line in Coconut source)
    class _coconut_data_fields_Yielded(_coconut_type_first_Stepped, _coconut_data_tuple_Yielded[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #155 (line in Coconut source)
        __match_args__ = ('x', 'rest')  #155 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_O_1', rest: 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]'):  #155 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #155 (line in Coconut source)
        @_coconut.property  #155 (line in Coconut source)
        def x(self) -> '_coconut_typevar_O_1':  #155 (line in Coconut source)
            raise _coconut.NotImplementedError()  #155 (line in Coconut source)
        @_coconut.property  #155 (line in Coconut source)
        def rest(self) -> 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]':  #155 (line in Coconut source)
            raise _coconut.NotImplementedError()  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    class _coconut_data_fields_Yielded(_coconut.NamedTuple("Yielded", [("x", '_coconut_typevar_O_1'), ("rest", 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]')]), _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #155 (line in Coconut source)
        __slots__ = ()  #155 (line in Coconut source)
class Yielded(_coconut_union_Stepped[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut_data_fields_Yielded[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.union_variant):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ('x', 'rest')  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        x: _coconut_typevar_O_1  #155 (line in Coconut source)
        rest: ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #155 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, rest,) = _coconut.data_field_getters(2)  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'rest'))  #155 (line in Coconut source)
if TYPE_CHECKING:  #156 (line in Coconut source)
    class _coconut_data_tuple_PutBack(_coconut.typing.Tuple['_coconut_typevar_I_1', 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #156 (line in Coconut source)
        pass  #156 (line in Coconut source)
    class _coconut_data_fields_PutBack(_coconut_type_first_Stepped, _coconut_data_tuple_PutBack[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #156 (line in Coconut source)
        __match_args__ = ('x', 'rest')  #156 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_I_1', rest: 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]'):  #156 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #156 (line in Coconut source)
        @_coconut.property  #156 (line in Coconut source)
        def x(self) -> '_coconut_typevar_I_1':  #156 (line in Coconut source)
            raise _coconut.NotImplementedError()  #156 (line in Coconut source)
        @_coconut.property  #156 (line in Coconut source)
        def rest(self) -> 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]':  #156 (line in Coconut source)
            raise _coconut.NotImplementedError()  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    class _coconut_data_fields_PutBack(_coconut.NamedTuple("PutBack", [("x", '_coconut_typevar_I_1'), ("rest", 'ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]')]), _coconut.typing.Generic[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]):  #156 (line in Coconut source)
        __slots__ = ()  #156 (line in Coconut source)
class PutBack(_coconut_union_Stepped[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut_data_fields_PutBack[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], _coconut.union_variant):  #156 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('x', 'rest')  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        x: _coconut_typevar_I_1  #156 (line in Coconut source)
        rest: ConduitT[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, rest,) = _coconut.data_field_getters(2)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'rest'))  #156 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    _coconut_never_type_Stepped: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Finished[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_Awaited[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_Yielded[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_PutBack[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #147 (line in Coconut source)
    Stepped: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Stepped, Finished[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], Awaited[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], Yielded[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1], PutBack[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_R_1]]  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    _coconut_union_Stepped.__union_variants__ = (Finished, Awaited, Yielded, PutBack)  #147 (line in Coconut source)
    _coconut_union_Stepped.__union__ = _coconut_union_Stepped  #147 (line in Coconut source)
    Stepped = _coconut_union_Stepped  #147 (line in Coconut source)

_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #159 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #159 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #159 (line in Coconut source)
if TYPE_CHECKING:  #159 (line in Coconut source)
    ConduitM = _coconut.TypeAliasType("ConduitM", 'ConduitT[_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_R_2]', type_params=(_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_R_2,))  # type: _coconut.typing.TypeAlias  #159 (line in Coconut source)
else:  #159 (line in Coconut source)
    ConduitM = _coconut_type_alias('ConduitM', 'ConduitT[_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_R_2]', _coconut.globals(), None, None, (_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_R_2,))  #159 (line in Coconut source)

#: type Source m o = ConduitT () o m (): yields Os
_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #161 (line in Coconut source)
if TYPE_CHECKING:  #161 (line in Coconut source)
    Source = _coconut.TypeAliasType("Source", 'ConduitT[T.Any, _coconut_typevar_O_3, Unit]', type_params=(_coconut_typevar_O_3,))  # type: _coconut.typing.TypeAlias  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    Source = _coconut_type_alias('Source', 'ConduitT[T.Any, _coconut_typevar_O_3, Unit]', _coconut.globals(), None, None, (_coconut_typevar_O_3,))  #161 (line in Coconut source)

#: type Conduit i m o = ConduitT i o m (): awaits Is and yields Os
_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #163 (line in Coconut source)
_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #163 (line in Coconut source)
if TYPE_CHECKING:  #163 (line in Coconut source)
    Conduit = _coconut.TypeAliasType("Conduit", 'ConduitT[_coconut_typevar_I_3, _coconut_typevar_O_4, Unit]', type_params=(_coconut_typevar_I_3, _coconut_typevar_O_4,))  # type: _coconut.typing.TypeAlias  #163 (line in Coconut source)
else:  #163 (line in Coconut source)
    Conduit = _coconut_type_alias('Conduit', 'ConduitT[_coconut_typevar_I_3, _coconut_typevar_O_4, Unit]', _coconut.globals(), None, None, (_coconut_typevar_I_3, _coconut_typevar_O_4,))  #163 (line in Coconut source)

#: type Sink i m r = ConduitT i Void m r: awaits Is and returns an R
_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", infer_variance=True)  #165 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #165 (line in Coconut source)
if TYPE_CHECKING:  #165 (line in Coconut source)
    Sink = _coconut.TypeAliasType("Sink", 'ConduitT[_coconut_typevar_I_4, T.Any, _coconut_typevar_R_3]', type_params=(_coconut_typevar_I_4, _coconut_typevar_R_3,))  # type: _coconut.typing.TypeAlias  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    Sink = _coconut_type_alias('Sink', 'ConduitT[_coconut_typevar_I_4, T.Any, _coconut_typevar_R_3]', _coconut.globals(), None, None, (_coconut_typevar_I_4, _coconut_typevar_R_3,))  #165 (line in Coconut source)

#: type Producer m o = forall i. ConduitT i o m ()
_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #167 (line in Coconut source)
if TYPE_CHECKING:  #167 (line in Coconut source)
    Producer = _coconut.TypeAliasType("Producer", 'ConduitT[T.Any, _coconut_typevar_O_5, Unit]', type_params=(_coconut_typevar_O_5,))  # type: _coconut.typing.TypeAlias  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    Producer = _coconut_type_alias('Producer', 'ConduitT[T.Any, _coconut_typevar_O_5, Unit]', _coconut.globals(), None, None, (_coconut_typevar_O_5,))  #167 (line in Coconut source)

#: type Consumer i m r = forall o. ConduitT i o m r
_coconut_typevar_I_5 = _coconut.typing.TypeVar("_coconut_typevar_I_5", infer_variance=True)  #169 (line in Coconut source)
_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #169 (line in Coconut source)
if TYPE_CHECKING:  #169 (line in Coconut source)
    Consumer = _coconut.TypeAliasType("Consumer", 'ConduitT[_coconut_typevar_I_5, T.Any, _coconut_typevar_R_4]', type_params=(_coconut_typevar_I_5, _coconut_typevar_R_4,))  # type: _coconut.typing.TypeAlias  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    Consumer = _coconut_type_alias('Consumer', 'ConduitT[_coconut_typevar_I_5, T.Any, _coconut_typevar_R_4]', _coconut.globals(), None, None, (_coconut_typevar_I_5, _coconut_typevar_R_4,))  #169 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    _C = _coconut.TypeAliasType("_C", 'ConduitT[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    _C = _coconut_type_alias('_C', 'ConduitT[T.Any, T.Any, T.Any]', _coconut.globals())  #171 (line in Coconut source)



@_coconut_tco  #174 (line in Coconut source)
def asConduit(p: T.Any) -> _C:  #174 (line in Coconut source)
    """
    asConduit :: ConduitT i o m r -> ConduitT i o m r
    -- resolves placeholders like pure(x) and lift(m) to ConduitT
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _done)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asConduit)  #174 (line in Coconut source)


_done: ConduitT[T.Any, T.Any, Unit] = _Return(())  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _run(p: _C, frames: T.Any) -> T.Any:  #185 (line in Coconut source)
    """Run p in the given frames, as an action of the inner monad."""  #186 (line in Coconut source)
    while True:  #185 (line in Coconut source)
        _coconut_case_match_to_0 = p  #186 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #188 (line in Coconut source)
        if TYPE_CHECKING:  #188 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #188 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #188 (line in Coconut source)
            x = _coconut.unmatched  #188 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Return):  #188 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Return, '_Return', 1)  #188 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #188 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #188 (line in Coconut source)
                _coconut_case_match_check_0 = True  #188 (line in Coconut source)
        if _coconut_case_match_check_0:  #188 (line in Coconut source)
            x = _coconut_match_set_name_x  #188 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #188 (line in Coconut source)
            return _coconut_tail_call_of(_return)(x, frames)  #189 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #190 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #190 (line in Coconut source)
                _coconut_match_set_name_frame = _coconut.unmatched  #190 (line in Coconut source)
                inner = _coconut.unmatched  #190 (line in Coconut source)
                frame = _coconut.unmatched  #190 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Under):  #190 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Under, '_Under', 2)  #190 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #190 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_1[0]  #190 (line in Coconut source)
                    _coconut_match_set_name_frame = _coconut_match_temp_1[1]  #190 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #190 (line in Coconut source)
            if _coconut_case_match_check_0:  #190 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #190 (line in Coconut source)
                frame = _coconut_match_set_name_frame  #190 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #190 (line in Coconut source)
                try:  #191 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #191 (line in Coconut source)
                except _coconut.NameError:  #191 (line in Coconut source)
                    _coconut_tre_check_0 = False  #191 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #191 (line in Coconut source)
                    (p, frames,) = (asConduit(inner), (frame, frames),)  #191 (line in Coconut source)
                    continue  #191 (line in Coconut source)
                else:  #191 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asConduit(inner), (frame, frames))  #191 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #192 (line in Coconut source)
            if TYPE_CHECKING:  #192 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #192 (line in Coconut source)
                _coconut_match_set_name_captured = _coconut.unmatched  #192 (line in Coconut source)
                _coconut_match_set_name_value = _coconut.unmatched  #192 (line in Coconut source)
                captured = _coconut.unmatched  #192 (line in Coconut source)
                value = _coconut.unmatched  #192 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Resume):  #192 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Resume, '_Resume', 2)  #192 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #192 (line in Coconut source)
                    _coconut_match_set_name_captured = _coconut_match_temp_2[0]  #192 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_2[1]  #192 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #192 (line in Coconut source)
            if _coconut_case_match_check_0:  #192 (line in Coconut source)
                captured = _coconut_match_set_name_captured  #192 (line in Coconut source)
                value = _coconut_match_set_name_value  #192 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #192 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(value, captured, frames)  #193 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #194 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Await):  #194 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Await, '_Await', 0)  #194 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #194 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #194 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #194 (line in Coconut source)
                return _coconut_tail_call_of(_await)(frames, ())  #195 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #196 (line in Coconut source)
                _coconut_match_set_name_output = _coconut.unmatched  #196 (line in Coconut source)
                output = _coconut.unmatched  #196 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Yield):  #196 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, _Yield, '_Yield', 1)  #196 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #196 (line in Coconut source)
                    _coconut_match_set_name_output = _coconut_match_temp_4[0]  #196 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #196 (line in Coconut source)
            if _coconut_case_match_check_0:  #196 (line in Coconut source)
                output = _coconut_match_set_name_output  #196 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #196 (line in Coconut source)
                return _coconut_tail_call_of(_yield)(output, frames, ())  #197 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #198 (line in Coconut source)
            if not TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, _Action)  #198 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #198 (line in Coconut source)
                if TYPE_CHECKING:  #198 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #198 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut.unmatched  #198 (line in Coconut source)
                    result = _coconut.unmatched  #198 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _Action)):  #198 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Action, '_Action', 1)  #198 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #198 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #198 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #198 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #198 (line in Coconut source)
                                _coconut_match_set_name_result = _coconut_match_temp_7[0]  #198 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #198 (line in Coconut source)
                if _coconut_case_match_check_0:  #198 (line in Coconut source)
                    result = _coconut_match_set_name_result  #198 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #198 (line in Coconut source)
                return _coconut_tail_call_of(_return)(result, frames)  #199 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #200 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #200 (line in Coconut source)
                if TYPE_CHECKING:  #200 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #200 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut.unmatched  #200 (line in Coconut source)
                    m = _coconut.unmatched  #200 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _Action)):  #200 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Action, '_Action', 1)  #200 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #200 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_8[0]  #200 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #200 (line in Coconut source)
                if _coconut_case_match_check_0:  #200 (line in Coconut source)
                    m = _coconut_match_set_name_m  #200 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #200 (line in Coconut source)
                return _coconut_tail_call_of((bind))(m, (lambda y: _return(y, frames)))  #201 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #202 (line in Coconut source)
                _coconut_match_set_name_unused = _coconut.unmatched  #202 (line in Coconut source)
                unused = _coconut.unmatched  #202 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Leftover):  #202 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_0, _Leftover, '_Leftover', 1)  #202 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #202 (line in Coconut source)
                    _coconut_match_set_name_unused = _coconut_match_temp_9[0]  #202 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #202 (line in Coconut source)
            if _coconut_case_match_check_0:  #202 (line in Coconut source)
                unused = _coconut_match_set_name_unused  #202 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #202 (line in Coconut source)
                return _coconut_tail_call_of(_put_back)(unused, frames, ())  #203 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                assert not _coconut.isinstance(p, (_Return, _Under, _Resume, _Await, _Yield, _Action, _Leftover))  #204 (line in Coconut source)
            raise TypeError(  #205 (line in Coconut source)
                f"not a conduit (use lift(m) for an action of the inner monad): {p!r}")  #206 (line in Coconut source)
        return None  #185 (line in Coconut source)

_coconut_recursive_func_0 = _run  #185 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #185 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def _return(x: T.Any, frames: T.Any) -> T.Any:  #210 (line in Coconut source)
    """Run the frames after the conduit inside them has returned x."""  #211 (line in Coconut source)
    while True:  #210 (line in Coconut source)
        if not frames:  #212 (line in Coconut source)
            return _coconut_tail_call_of(pure)(x)  #213 (line in Coconut source)
        frame, rest = frames  #214 (line in Coconut source)
        _coconut_case_match_to_1 = frame  #215 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #216 (line in Coconut source)
        if TYPE_CHECKING:  #216 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #216 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #216 (line in Coconut source)
            func = _coconut.unmatched  #216 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Then):  #216 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Then and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Then, '_Then', 1)  #216 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #216 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10[0]  #216 (line in Coconut source)
                _coconut_case_match_check_1 = True  #216 (line in Coconut source)
        if _coconut_case_match_check_1:  #216 (line in Coconut source)
            func = _coconut_match_set_name_func  #216 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #216 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asConduit(func(x)), rest)  #217 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #218 (line in Coconut source)
                _coconut_match_set_name_captured = _coconut.unmatched  #218 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut.unmatched  #218 (line in Coconut source)
                captured = _coconut.unmatched  #218 (line in Coconut source)
                finish = _coconut.unmatched  #218 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Waiting):  #218 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Waiting and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Waiting, '_Waiting', 2)  #218 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #218 (line in Coconut source)
                    _coconut_match_set_name_captured = _coconut_match_temp_11[0]  #218 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_11[1]  #218 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #218 (line in Coconut source)
            if _coconut_case_match_check_1:  #218 (line in Coconut source)
                captured = _coconut_match_set_name_captured  #218 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #218 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #218 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(  #219 (line in Coconut source)
                    nothing, captured, (_Fused(None, (), Just(x), finish), rest))  #220 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #222 (line in Coconut source)
            if TYPE_CHECKING:  #222 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #222 (line in Coconut source)
                _coconut_match_set_name_source = _coconut.unmatched  #222 (line in Coconut source)
                _coconut_match_set_name_leftovers = _coconut.unmatched  #222 (line in Coconut source)
                _coconut_match_set_name_ended = _coconut.unmatched  #222 (line in Coconut source)
                _coconut_match_set_name_at_end = _coconut.unmatched  #222 (line in Coconut source)
                source = _coconut.unmatched  #222 (line in Coconut source)
                leftovers = _coconut.unmatched  #222 (line in Coconut source)
                ended = _coconut.unmatched  #222 (line in Coconut source)
                at_end = _coconut.unmatched  #222 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Fused):  #222 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Fused and _coconut.len(_coconut_case_match_to_1) == 4 else _coconut_match_data_fields(_coconut_case_match_to_1, _Fused, '_Fused', 4)  #222 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #222 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_12[0]  #222 (line in Coconut source)
                    _coconut_match_set_name_leftovers = _coconut_match_temp_12[1]  #222 (line in Coconut source)
                    _coconut_match_set_name_ended = _coconut_match_temp_12[2]  #222 (line in Coconut source)
                    _coconut_match_set_name_at_end = _coconut_match_temp_12[3]  #222 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #222 (line in Coconut source)
            if _coconut_case_match_check_1:  #222 (line in Coconut source)
                source = _coconut_match_set_name_source  #222 (line in Coconut source)
                leftovers = _coconut_match_set_name_leftovers  #222 (line in Coconut source)
                ended = _coconut_match_set_name_ended  #222 (line in Coconut source)
                at_end = _coconut_match_set_name_at_end  #222 (line in Coconut source)
            if _coconut_case_match_check_1 and not (at_end is not None):  #222 (line in Coconut source)
                _coconut_case_match_check_1 = False  #222 (line in Coconut source)

            if _coconut_case_match_check_1 is True:  #222 (line in Coconut source)
                if TYPE_CHECKING:  #222 (line in Coconut source)
                    assert at_end is not None  #222 (line in Coconut source)
                return _coconut_tail_call_of(_run)(at_end(x, source, leftovers, ended), rest)  #223 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #224 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Step):  #224 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Step and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _Step, '_Step', 0)  #224 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #224 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #224 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #224 (line in Coconut source)
                try:  #225 (line in Coconut source)
                    _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #225 (line in Coconut source)
                except _coconut.NameError:  #225 (line in Coconut source)
                    _coconut_tre_check_0 = False  #225 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #225 (line in Coconut source)
                    (x, frames,) = (Finished(x), rest,)  #225 (line in Coconut source)
                    continue  #225 (line in Coconut source)
                else:  #225 (line in Coconut source)
                    return _coconut_tail_call_of(_return)(Finished(x), rest)  #225 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #226 (line in Coconut source)
            try:  #227 (line in Coconut source)
                _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #227 (line in Coconut source)
            except _coconut.NameError:  #227 (line in Coconut source)
                _coconut_tre_check_0 = False  #227 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #227 (line in Coconut source)
                (x, frames,) = (x, rest,)  #227 (line in Coconut source)
                continue  #227 (line in Coconut source)
            else:  #227 (line in Coconut source)
                return _coconut_tail_call_of(_return)(x, rest)  #227 (line in Coconut source)

        return None  #210 (line in Coconut source)

_coconut_recursive_func_1 = _return  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_return)  #210 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _reinstate(x: T.Any, captured: T.Any, frames: T.Any) -> T.Any:  #230 (line in Coconut source)
    """Return x to the captured frames (outermost first), put back around frames."""  #231 (line in Coconut source)
    while True:  #230 (line in Coconut source)
        if not captured:  #232 (line in Coconut source)
            return _coconut_tail_call_of(_return)(x, frames)  #233 (line in Coconut source)
        frame, rest = captured  #234 (line in Coconut source)
        try:  #235 (line in Coconut source)
            _coconut_tre_check_0 = _reinstate is _coconut_recursive_func_2  #235 (line in Coconut source)
        except _coconut.NameError:  #235 (line in Coconut source)
            _coconut_tre_check_0 = False  #235 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #235 (line in Coconut source)
            (x, captured, frames,) = (x, rest, (frame, frames),)  #235 (line in Coconut source)
            continue  #235 (line in Coconut source)
        else:  #235 (line in Coconut source)
            return _coconut_tail_call_of(_reinstate)(x, rest, (frame, frames))  #235 (line in Coconut source)
        return None  #230 (line in Coconut source)







_coconut_recursive_func_2 = _reinstate  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reinstate)  #230 (line in Coconut source)


# These three find the frame that handles what happened. (Nothing upstream of it
#  all is the same as something upstream that has ended.) The frames in between
#  are nearly always _Then, so that comes first.
@_coconut_tco  #243 (line in Coconut source)
def _await(frames: T.Any, captured: T.Any) -> T.Any:  #243 (line in Coconut source)
    while True:  #243 (line in Coconut source)
        if not frames:  #244 (line in Coconut source)
            return _coconut_tail_call_of(_reinstate)(nothing, captured, ())  #245 (line in Coconut source)
        frame, rest = frames  #246 (line in Coconut source)
        _coconut_case_match_to_2 = frame  #247 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #248 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Then):  #248 (line in Coconut source)
            _coconut_case_match_check_2 = True  #248 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                assert _coconut.isinstance(frame, _Then)  #248 (line in Coconut source)
            try:  #249 (line in Coconut source)
                _coconut_tre_check_0 = _await is _coconut_recursive_func_3  #249 (line in Coconut source)
            except _coconut.NameError:  #249 (line in Coconut source)
                _coconut_tre_check_0 = False  #249 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #249 (line in Coconut source)
                (frames, captured,) = (rest, (frame, captured),)  #249 (line in Coconut source)
                continue  #249 (line in Coconut source)
            else:  #249 (line in Coconut source)
                return _coconut_tail_call_of(_await)(rest, (frame, captured))  #249 (line in Coconut source)


        if _coconut_case_match_check_2 is False:  #251 (line in Coconut source)
            if not TYPE_CHECKING:  #251 (line in Coconut source)
                _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_2, _Fused)  #251 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #251 (line in Coconut source)
                if TYPE_CHECKING:  #251 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #251 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut.unmatched  #251 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #251 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut.unmatched  #251 (line in Coconut source)
                    _coconut_match_set_name_ended = _coconut.unmatched  #251 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut.unmatched  #251 (line in Coconut source)
                    source = _coconut.unmatched  #251 (line in Coconut source)
                    x = _coconut.unmatched  #251 (line in Coconut source)
                    xs = _coconut.unmatched  #251 (line in Coconut source)
                    ended = _coconut.unmatched  #251 (line in Coconut source)
                    finish = _coconut.unmatched  #251 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _Fused)):  #251 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Fused and _coconut.len(_coconut_case_match_to_2) == 4 else _coconut_match_data_fields(_coconut_case_match_to_2, _Fused, '_Fused', 4)  #251 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #251 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_14[0]  #251 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14[1]  #251 (line in Coconut source)
                        _coconut_match_set_name_ended = _coconut_match_temp_14[2]  #251 (line in Coconut source)
                        _coconut_match_set_name_finish = _coconut_match_temp_14[3]  #251 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2):  #251 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_15[0]  #251 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_15[1]  #251 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #251 (line in Coconut source)
                if _coconut_case_match_check_2:  #251 (line in Coconut source)
                    source = _coconut_match_set_name_source  #251 (line in Coconut source)
                    x = _coconut_match_set_name_x  #251 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #251 (line in Coconut source)
                    ended = _coconut_match_set_name_ended  #251 (line in Coconut source)
                    finish = _coconut_match_set_name_finish  #251 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #251 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case _Fused(source, (x, xs), ended, finish)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #251 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #251 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(  #252 (line in Coconut source)
                    Just(x), captured, (_Fused(source, xs, ended, finish), rest))  #253 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #255 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #255 (line in Coconut source)
                if TYPE_CHECKING:  #255 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #255 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut.unmatched  #255 (line in Coconut source)
                    _coconut_match_set_name_at_end = _coconut.unmatched  #255 (line in Coconut source)
                    source = _coconut.unmatched  #255 (line in Coconut source)
                    at_end = _coconut.unmatched  #255 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _Fused)):  #255 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Fused and _coconut.len(_coconut_case_match_to_2) == 4 else _coconut_match_data_fields(_coconut_case_match_to_2, _Fused, '_Fused', 4)  #255 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #255 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_16[0]  #255 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[2]  #255 (line in Coconut source)
                        _coconut_match_set_name_at_end = _coconut_match_temp_16[3]  #255 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_17, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #255 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #255 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #255 (line in Coconut source)
                if _coconut_case_match_check_2:  #255 (line in Coconut source)
                    source = _coconut_match_set_name_source  #255 (line in Coconut source)
                    at_end = _coconut_match_set_name_at_end  #255 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #255 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asConduit(source), (_Waiting(captured, at_end), rest))  #256 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #258 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #258 (line in Coconut source)
                if TYPE_CHECKING:  #258 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #258 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _Fused)):  #258 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #258 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #258 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(nothing, captured, frames)  #259 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #261 (line in Coconut source)
            if TYPE_CHECKING:  #261 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #261 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_Then, _Fused))  #261 (line in Coconut source)
                _coconut_match_set_name_feed = _coconut.unmatched  #261 (line in Coconut source)
                feed = _coconut.unmatched  #261 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Feed):  #261 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Feed and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Feed, '_Feed', 2)  #261 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #261 (line in Coconut source)
                    _coconut_match_set_name_feed = _coconut_match_temp_19[0]  #261 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #261 (line in Coconut source)
            if _coconut_case_match_check_2:  #261 (line in Coconut source)
                feed = _coconut_match_set_name_feed  #261 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #261 (line in Coconut source)
                if TYPE_CHECKING:  #261 (line in Coconut source)
                    assert _coconut.isinstance(frame, _Feed)  #261 (line in Coconut source)
                return _coconut_tail_call_of(_run)(  #262 (line in Coconut source)
                    asConduit(feed), (_Then(lambda y: _Under(_Resume(captured, y), frame)), rest))  #263 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #266 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Step):  #266 (line in Coconut source)
                _coconut_case_match_check_2 = True  #266 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #266 (line in Coconut source)
                return _coconut_tail_call_of(_return)(Awaited(_coconut_partial(_Resume, captured)), rest)  #267 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_Feed, _Step))  #269 (line in Coconut source)
            return _coconut_tail_call_of(_await)(rest, (frame, captured))  #270 (line in Coconut source)
        return None  #243 (line in Coconut source)

_coconut_recursive_func_3 = _await  #243 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_await)  #243 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def _yield(x: T.Any, frames: T.Any, captured: T.Any) -> T.Any:  #273 (line in Coconut source)
    while True:  #273 (line in Coconut source)
        if not frames:  #274 (line in Coconut source)
            raise TypeError(  #275 (line in Coconut source)
                "runConduit: the conduit still yields (consume it all with sinkNull or another sink)")  #276 (line in Coconut source)
        frame, rest = frames  #278 (line in Coconut source)
        _coconut_case_match_to_3 = frame  #279 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #280 (line in Coconut source)
        if TYPE_CHECKING:  #280 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #280 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Then):  #280 (line in Coconut source)
            _coconut_case_match_check_3 = True  #280 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                assert _coconut.isinstance(frame, _Then)  #280 (line in Coconut source)
            try:  #281 (line in Coconut source)
                _coconut_tre_check_0 = _yield is _coconut_recursive_func_4  #281 (line in Coconut source)
            except _coconut.NameError:  #281 (line in Coconut source)
                _coconut_tre_check_0 = False  #281 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #281 (line in Coconut source)
                (x, frames, captured,) = (x, rest, (frame, captured),)  #281 (line in Coconut source)
                continue  #281 (line in Coconut source)
            else:  #281 (line in Coconut source)
                return _coconut_tail_call_of(_yield)(x, rest, (frame, captured))  #281 (line in Coconut source)


        if _coconut_case_match_check_3 is False:  #283 (line in Coconut source)
            if TYPE_CHECKING:  #283 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #283 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut.unmatched  #283 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut.unmatched  #283 (line in Coconut source)
                waiting = _coconut.unmatched  #283 (line in Coconut source)
                finish = _coconut.unmatched  #283 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Waiting):  #283 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Waiting and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Waiting, '_Waiting', 2)  #283 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #283 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_20[0]  #283 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_20[1]  #283 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #283 (line in Coconut source)
            if _coconut_case_match_check_3:  #283 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #283 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #283 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #283 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(  #284 (line in Coconut source)
                    Just(x),  #285 (line in Coconut source)
                    waiting,  #286 (line in Coconut source)
                    (_Fused(_Resume(captured, ()), (), nothing, finish), rest))  #287 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #289 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_Then, _Waiting))  #289 (line in Coconut source)
                _coconut_match_set_name_body = _coconut.unmatched  #289 (line in Coconut source)
                body = _coconut.unmatched  #289 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _For):  #289 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _For and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _For, '_For', 1)  #289 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #289 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_21[0]  #289 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #289 (line in Coconut source)
            if _coconut_case_match_check_3:  #289 (line in Coconut source)
                body = _coconut_match_set_name_body  #289 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #289 (line in Coconut source)
                if TYPE_CHECKING:  #289 (line in Coconut source)
                    assert _coconut.isinstance(frame, _For)  #289 (line in Coconut source)
                return _coconut_tail_call_of(_run)(  #290 (line in Coconut source)
                    asConduit(body(x)),  #291 (line in Coconut source)
                    (_Then(lambda _: _Under(_Resume(captured, ()), frame)), rest))  #292 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #295 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Step):  #295 (line in Coconut source)
                _coconut_case_match_check_3 = True  #295 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #295 (line in Coconut source)
                return _coconut_tail_call_of(_return)(Yielded(x, _Resume(captured, ())), rest)  #296 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_For, _Step))  #298 (line in Coconut source)
            return _coconut_tail_call_of(_yield)(x, rest, (frame, captured))  #299 (line in Coconut source)
        return None  #273 (line in Coconut source)

_coconut_recursive_func_4 = _yield  #273 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_yield)  #273 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _put_back(x: T.Any, frames: T.Any, captured: T.Any) -> T.Any:  #302 (line in Coconut source)
    while True:  #302 (line in Coconut source)
        if not frames:  #303 (line in Coconut source)
            return _coconut_tail_call_of(_reinstate)((), captured, ())  #304 (line in Coconut source)
        frame, rest = frames  #305 (line in Coconut source)
        _coconut_case_match_to_4 = frame  #306 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #307 (line in Coconut source)
        if TYPE_CHECKING:  #307 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #307 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, _Then):  #307 (line in Coconut source)
            _coconut_case_match_check_4 = True  #307 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #307 (line in Coconut source)
            if TYPE_CHECKING:  #307 (line in Coconut source)
                assert _coconut.isinstance(frame, _Then)  #307 (line in Coconut source)
            try:  #308 (line in Coconut source)
                _coconut_tre_check_0 = _put_back is _coconut_recursive_func_5  #308 (line in Coconut source)
            except _coconut.NameError:  #308 (line in Coconut source)
                _coconut_tre_check_0 = False  #308 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #308 (line in Coconut source)
                (x, frames, captured,) = (x, rest, (frame, captured),)  #308 (line in Coconut source)
                continue  #308 (line in Coconut source)
            else:  #308 (line in Coconut source)
                return _coconut_tail_call_of(_put_back)(x, rest, (frame, captured))  #308 (line in Coconut source)


        if _coconut_case_match_check_4 is False:  #310 (line in Coconut source)
            if TYPE_CHECKING:  #310 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #310 (line in Coconut source)
                _coconut_match_set_name_source = _coconut.unmatched  #310 (line in Coconut source)
                _coconut_match_set_name_leftovers = _coconut.unmatched  #310 (line in Coconut source)
                _coconut_match_set_name_ended = _coconut.unmatched  #310 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut.unmatched  #310 (line in Coconut source)
                source = _coconut.unmatched  #310 (line in Coconut source)
                leftovers = _coconut.unmatched  #310 (line in Coconut source)
                ended = _coconut.unmatched  #310 (line in Coconut source)
                finish = _coconut.unmatched  #310 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _Fused):  #310 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Fused and _coconut.len(_coconut_case_match_to_4) == 4 else _coconut_match_data_fields(_coconut_case_match_to_4, _Fused, '_Fused', 4)  #310 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #310 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_22[0]  #310 (line in Coconut source)
                    _coconut_match_set_name_leftovers = _coconut_match_temp_22[1]  #310 (line in Coconut source)
                    _coconut_match_set_name_ended = _coconut_match_temp_22[2]  #310 (line in Coconut source)
                    _coconut_match_set_name_finish = _coconut_match_temp_22[3]  #310 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #310 (line in Coconut source)
            if _coconut_case_match_check_4:  #310 (line in Coconut source)
                source = _coconut_match_set_name_source  #310 (line in Coconut source)
                leftovers = _coconut_match_set_name_leftovers  #310 (line in Coconut source)
                ended = _coconut_match_set_name_ended  #310 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #310 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #310 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(  #311 (line in Coconut source)
                    (), captured, (_Fused(source, (x, leftovers), ended, finish), rest))  #312 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #314 (line in Coconut source)
            if TYPE_CHECKING:  #314 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #314 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_Then, _Fused))  #314 (line in Coconut source)
                _coconut_match_set_name_back = _coconut.unmatched  #314 (line in Coconut source)
                back = _coconut.unmatched  #314 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _Feed):  #314 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is _Feed and _coconut.len(_coconut_case_match_to_4) == 2 else _coconut_match_data_fields(_coconut_case_match_to_4, _Feed, '_Feed', 2)  #314 (line in Coconut source)
                if _coconut_match_temp_23 is not None:  #314 (line in Coconut source)
                    _coconut_match_set_name_back = _coconut_match_temp_23[1]  #314 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #314 (line in Coconut source)
            if _coconut_case_match_check_4:  #314 (line in Coconut source)
                back = _coconut_match_set_name_back  #314 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #314 (line in Coconut source)
                if TYPE_CHECKING:  #314 (line in Coconut source)
                    assert _coconut.isinstance(frame, _Feed)  #314 (line in Coconut source)
                return _coconut_tail_call_of(_run)(  #315 (line in Coconut source)
                    asConduit(back(x)),  #316 (line in Coconut source)
                    (_Then(lambda _: _Under(_Resume(captured, ()), frame)), rest))  #317 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #320 (line in Coconut source)
            if TYPE_CHECKING:  #320 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #320 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _Step):  #320 (line in Coconut source)
                _coconut_case_match_check_4 = True  #320 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #320 (line in Coconut source)
                return _coconut_tail_call_of(_return)(PutBack(x, _Resume(captured, ())), rest)  #321 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #323 (line in Coconut source)
            if TYPE_CHECKING:  #323 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_Feed, _Step))  #323 (line in Coconut source)
            return _coconut_tail_call_of(_put_back)(x, rest, (frame, captured))  #324 (line in Coconut source)
        return None  #302 (line in Coconut source)




_coconut_recursive_func_5 = _put_back  #302 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_back)  #302 (line in Coconut source)


# Running conduits:
@_coconut_tco  #330 (line in Coconut source)
def runConduit(p: ConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #330 (line in Coconut source)
    """
    runConduit :: Monad m => ConduitT () Void m r -> m r
    -- a TypeError if it yields anything
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asConduit(p), ())  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConduit)  #330 (line in Coconut source)


_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #338 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def runConduitPure(p: ConduitT[T.Any, T.Any, _coconut_typevar_R_5]) -> _coconut_typevar_R_5:  #338 (line in Coconut source)
    """
    runConduitPure :: ConduitT () Void Identity r -> r
    -- runs a conduit that doesn't have any effects, except that one that uses
    --  throwM, such as Data.Conduit.Attoparsec's sinkParser, raises the exception
    """  #343 (line in Coconut source)
    m: T.Any = runConduit(p)  #344 (line in Coconut source)
    if (isinstance)(m, ThrowM):  #345 (line in Coconut source)
        raise m.exc  #346 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)((asTypeOf)(m, Identity(None)))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConduitPure)  #338 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def runConduitRes(p: ConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #350 (line in Coconut source)
    """
    runConduitRes :: MonadUnliftIO m => ConduitT () Void (ResourceT m) r -> m r
    -- runs a conduit that uses resources, such as files, and frees them
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(runResourceT)(runConduit(p))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConduitRes)  #350 (line in Coconut source)


_coconut_typevar_I_6 = _coconut.typing.TypeVar("_coconut_typevar_I_6", infer_variance=True)  #358 (line in Coconut source)
_coconut_typevar_O_6 = _coconut.typing.TypeVar("_coconut_typevar_O_6", infer_variance=True)  #358 (line in Coconut source)
_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #358 (line in Coconut source)

def step(p: ConduitT[_coconut_typevar_I_6, _coconut_typevar_O_6, _coconut_typevar_R_6]) -> ConduitT[T.Any, T.Any, Stepped[_coconut_typevar_I_6, _coconut_typevar_O_6, _coconut_typevar_R_6]]:  #358 (line in Coconut source)
    """
    step(p) runs p until it finishes, awaits, yields, or puts something back.
    It's what to write a conduit with when that has to look inside of another
    one, as zipSources does.
    """  #363 (line in Coconut source)
    return _Under(p, _Step())  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(step)  #358 (line in Coconut source)


def through(run: _coconut.typing.Callable[[T.Any], T.Any], go_on: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> _C:  #367 (line in Coconut source)
    """
    through(run, go_on, p) changes the monad that p runs in: p goes up to
    whatever it does next as one action of its own monad, which run turns into
    an action of another, and go_on makes the rest of the conduit from that
    action's result. It's what transPipe and Data.Conduit.Lift are made of.
    """  #373 (line in Coconut source)
    return _Under(_done, _Then(lambda _: _Under(_Action(run(runConduit(step(p)))), _Then(go_on))))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(through)  #367 (line in Coconut source)


if TYPE_CHECKING:  #377 (line in Coconut source)
    @_coconut_tco  #377 (line in Coconut source)
    def proceed(done: _coconut.typing.Callable[[T.Any], T.Any], again: _coconut.typing.Callable[[T.Any], _C], stepped: Stepped[T.Any, T.Any, T.Any]) -> _C:  #377 (line in Coconut source)
        """
    proceed(done, again, stepped) is the conduit that goes on from stepped, by
    returning done(result), or by doing what it did and then going on with
    again(the rest of the conduit).
    """  #377 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #377 (line in Coconut source)
            if _coconut.isinstance(stepped, Finished) or _coconut.isinstance(stepped, Awaited) or _coconut.isinstance(stepped, Yielded) or _coconut.isinstance(stepped, PutBack):  #377 (line in Coconut source)
                pass  #377 (line in Coconut source)
            else:  #377 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #377 (line in Coconut source)
        if _coconut.isinstance(stepped, Finished):  #388 (line in Coconut source)
            result = stepped.result  #388 (line in Coconut source)
            return _Return(done(result))  #388 (line in Coconut source)
        if _coconut.isinstance(stepped, Awaited):  #389 (line in Coconut source)
            resume = stepped.resume  #389 (line in Coconut source)
            return (bind)(_Await(), (lambda x: again(resume(x))))  #389 (line in Coconut source)
        if _coconut.isinstance(stepped, Yielded):  #390 (line in Coconut source)
            _coconut_case_x_0 = stepped.x  #390 (line in Coconut source)
            _coconut_case_rest_0 = stepped.rest  #390 (line in Coconut source)
            return (bind)(_Yield(_coconut_case_x_0), (lambda _: again(_coconut_case_rest_0)))  #390 (line in Coconut source)
        if _coconut.isinstance(stepped, PutBack):  #391 (line in Coconut source)
            _coconut_case_x_1 = stepped.x  #391 (line in Coconut source)
            _coconut_case_rest_1 = stepped.rest  #391 (line in Coconut source)
            return (bind)(_Leftover(_coconut_case_x_1), (lambda _: again(_coconut_case_rest_1)))  #391 (line in Coconut source)


        # Making conduits:


        #: await :: Monad m => ConduitT i o m (Maybe i)
        #: -- the next input, or Nothing if there won't be any more
        raise _coconut.NotImplementedError  #377 (line in Coconut source)
else:  #377 (line in Coconut source)
    @_coconut_tco  #377 (line in Coconut source)
    @_coconut_match_params('3 done, again, stepped', {"done": '_coconut.typing.Callable[[T.Any], T.Any]', "again": '_coconut.typing.Callable[[T.Any], _C]', "stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": '_C'})  #377 (line in Coconut source)
    def proceed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #377 (line in Coconut source)
        """
    proceed(done, again, stepped) is the conduit that goes on from stepped, by
    returning done(result), or by doing what it did and then going on with
    again(the rest of the conduit).
    """  #377 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #377 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #377 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #377 (line in Coconut source)
        if not _coconut_match_check_0:  #388 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #388 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[0]  #388 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2]  #388 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Finished):  #388 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Finished and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, Finished, 'Finished', 1)  #388 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #388 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_25[0]  #388 (line in Coconut source)
                        if not _coconut_match_kwargs:  #388 (line in Coconut source)
                            _coconut_match_check_0 = True  #388 (line in Coconut source)
            if _coconut_match_check_0:  #388 (line in Coconut source)
                done = _coconut_match_set_name_done  #388 (line in Coconut source)
                result = _coconut_match_set_name_result  #388 (line in Coconut source)

                return _Return(done(result))  #388 (line in Coconut source)

        if not _coconut_match_check_0:  #389 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #389 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #389 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2]  #389 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Awaited):  #389 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Awaited and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, Awaited, 'Awaited', 1)  #389 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #389 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_27[0]  #389 (line in Coconut source)
                        if not _coconut_match_kwargs:  #389 (line in Coconut source)
                            _coconut_match_check_0 = True  #389 (line in Coconut source)
            if _coconut_match_check_0:  #389 (line in Coconut source)
                again = _coconut_match_set_name_again  #389 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #389 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Await(), (lambda x: again(resume(x))))  #389 (line in Coconut source)

        if not _coconut_match_check_0:  #390 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #390 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #390 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2]  #390 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Yielded):  #390 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Yielded and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, Yielded, 'Yielded', 2)  #390 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #390 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29[0]  #390 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_29[1]  #390 (line in Coconut source)
                        if not _coconut_match_kwargs:  #390 (line in Coconut source)
                            _coconut_match_check_0 = True  #390 (line in Coconut source)
            if _coconut_match_check_0:  #390 (line in Coconut source)
                again = _coconut_match_set_name_again  #390 (line in Coconut source)
                x = _coconut_match_set_name_x  #390 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #390 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Yield(x), (lambda _: again(rest)))  #390 (line in Coconut source)

        if not _coconut_match_check_0:  #391 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #391 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #391 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2]  #391 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, PutBack):  #391 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is PutBack and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, PutBack, 'PutBack', 2)  #391 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #391 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[0]  #391 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_31[1]  #391 (line in Coconut source)
                        if not _coconut_match_kwargs:  #391 (line in Coconut source)
                            _coconut_match_check_0 = True  #391 (line in Coconut source)
            if _coconut_match_check_0:  #391 (line in Coconut source)
                again = _coconut_match_set_name_again  #391 (line in Coconut source)
                x = _coconut_match_set_name_x  #391 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #391 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Leftover(x), (lambda _: again(rest)))  #391 (line in Coconut source)








        if _coconut_match_check_0 is False:  #377 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def proceed', _coconut_match_args, _coconut_match_kwargs)  #377 (line in Coconut source)




await_: ConduitT[T.Any, T.Any, Maybe[T.Any]] = _Await()  #399 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #399 (line in Coconut source)


_coconut_typevar_O_7 = _coconut.typing.TypeVar("_coconut_typevar_O_7", infer_variance=True)  #402 (line in Coconut source)

def yield_(x: _coconut_typevar_O_7) -> ConduitT[T.Any, _coconut_typevar_O_7, Unit]:  #402 (line in Coconut source)
    """
    yield :: Monad m => o -> ConduitT i o m ()
    -- (nothing after it runs if whatever is downstream finishes first)
    """  #406 (line in Coconut source)
    return _Yield(x)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yield_)  #402 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def yieldM(m: T.Any) -> ConduitT[T.Any, T.Any, Unit]:  #410 (line in Coconut source)
    """
    yieldM :: Monad m => m o -> ConduitT i o m ()
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(m), _Yield)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yieldM)  #410 (line in Coconut source)


_coconut_typevar_I_7 = _coconut.typing.TypeVar("_coconut_typevar_I_7", infer_variance=True)  #417 (line in Coconut source)

def leftover(x: _coconut_typevar_I_7) -> ConduitT[_coconut_typevar_I_7, T.Any, Unit]:  #417 (line in Coconut source)
    """
    leftover :: i -> ConduitT i o m ()
    -- puts an input back, so that it's what the next await gives. It's only for
    --  something that was awaited: it's lost if this is the last conduit that
    --  reads from what's upstream.
    """  #423 (line in Coconut source)
    return _Leftover(x)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftover)  #417 (line in Coconut source)


_coconut_typevar_I_8 = _coconut.typing.TypeVar("_coconut_typevar_I_8", infer_variance=True)  #427 (line in Coconut source)
_coconut_typevar_O_8 = _coconut.typing.TypeVar("_coconut_typevar_O_8", infer_variance=True)  #427 (line in Coconut source)

def awaitForever(func: _coconut.typing.Callable[[_coconut_typevar_I_8], ConduitT[_coconut_typevar_I_8, _coconut_typevar_O_8, T.Any]]) -> ConduitT[_coconut_typevar_I_8, _coconut_typevar_O_8, Unit]:  #427 (line in Coconut source)
    """
    awaitForever :: Monad m => (i -> ConduitT i o m r) -> ConduitT i o m ()
    -- runs func on every input
    """  #431 (line in Coconut source)
    return _Under(_Await(), _Then(_coconut_partial(_for_ever, func)))  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(awaitForever)  #427 (line in Coconut source)


if TYPE_CHECKING:  #435 (line in Coconut source)
    def _for_ever(func: _coconut.typing.Callable[[T.Any], _C], x: Maybe[T.Any]) -> _C:  #435 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #437 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #437 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #437 (line in Coconut source)
            return _Under(func(_coconut_case_x_2), _Then(lambda _: awaitForever(func)))  #437 (line in Coconut source)
        return _done  #438 (line in Coconut source)


# The same type covers all of these:

#: toProducer :: Monad m => ConduitT () a m () -> ConduitT i a m ()
else:  #435 (line in Coconut source)
    @_coconut_match_params('2 func, x', {"func": '_coconut.typing.Callable[[T.Any], _C]', "x": 'Maybe[T.Any]', "return": '_C'})  #435 (line in Coconut source)
    def _for_ever(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #435 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #435 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #435 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #435 (line in Coconut source)
        if not _coconut_match_check_1:  #437 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #437 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #437 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #437 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #437 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Just, 'Just', 1)  # type: _coconut_matched_fields  #437 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #437 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33[0]  #437 (line in Coconut source)
                        if not _coconut_match_kwargs:  #437 (line in Coconut source)
                            _coconut_match_check_1 = True  #437 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #437 (line in Coconut source)
                        _coconut_match_check_1 = None  #437 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_32, Just, 'Just', 1, ())  #437 (line in Coconut source)
            if _coconut_match_check_1:  #437 (line in Coconut source)
                func = _coconut_match_set_name_func  #437 (line in Coconut source)
                x = _coconut_match_set_name_x  #437 (line in Coconut source)

                return _Under(func(x), _Then(lambda _: awaitForever(func)))  #437 (line in Coconut source)

        if not _coconut_match_check_1:  #438 (line in Coconut source)
            if _coconut_match_args_len == 2:  #438 (line in Coconut source)
                if not _coconut_match_kwargs:  #438 (line in Coconut source)
                    _coconut_match_check_1 = True  #438 (line in Coconut source)
            if _coconut_match_check_1:  #438 (line in Coconut source)

                return _done  #438 (line in Coconut source)






        if not _coconut_match_check_1:  #435 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _for_ever', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #435 (line in Coconut source)




toProducer = asConduit  #444 (line in Coconut source)
#: toConsumer :: Monad m => ConduitT a Void m b -> ConduitT a o m b
toConsumer = asConduit  #446 (line in Coconut source)


_coconut_typevar_I_9 = _coconut.typing.TypeVar("_coconut_typevar_I_9", infer_variance=True)  #449 (line in Coconut source)
_coconut_typevar_O_9 = _coconut.typing.TypeVar("_coconut_typevar_O_9", infer_variance=True)  #449 (line in Coconut source)
_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #449 (line in Coconut source)

@_coconut_tco  #458 (line in Coconut source)
def bracketP(  #449 (line in Coconut source)
    acquire: T.Any,  #450 (line in Coconut source)
    free: _coconut.typing.Callable[[T.Any], T.Any],  #451 (line in Coconut source)
    use: _coconut.typing.Callable[[T.Any], ConduitT[_coconut_typevar_I_9, _coconut_typevar_O_9, _coconut_typevar_R_7]]  #452 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_I_9, _coconut_typevar_O_9, _coconut_typevar_R_7]:  #453 (line in Coconut source)
    """
    bracketP :: MonadResource m => IO a -> (a -> IO ()) -> (a -> ConduitT i o m r) -> ConduitT i o m r
    -- bracket, for a conduit in a ResourceT: the resource is freed when use
    --  finishes, or at the end of the ResourceT if it doesn't get that far
    """  #458 (line in Coconut source)
    @_coconut_tco  #459 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #459 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #459 (line in Coconut source)
        if TYPE_CHECKING:  #459 (line in Coconut source)
            _coconut_match_set_name_key = _coconut.unmatched  #459 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #459 (line in Coconut source)
            key = _coconut.unmatched  #459 (line in Coconut source)
            x = _coconut.unmatched  #459 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #460 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #459 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #459 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((key, x))', _coconut_match_args, _coconut_match_kwargs)  #459 (line in Coconut source)
        _coconut_match_temp_34 = _coconut_match_args[0]  #459 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 2)):  #459 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((key, x))', _coconut_match_args, _coconut_match_kwargs)  #459 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_match_temp_34[0]  #459 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_34[1]  #459 (line in Coconut source)
        if _coconut_match_kwargs:  #459 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((key, x))', _coconut_match_args, _coconut_match_kwargs)  #459 (line in Coconut source)
        key = _coconut_match_set_name_key  #459 (line in Coconut source)
        x = _coconut_match_set_name_x  #459 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #459 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((key, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #459 (line in Coconut source)
        return _coconut_tail_call_of((bind))(use(x), (lambda result: (bind)(_Action(release(key)), const(_Return(result)))))  #460 (line in Coconut source)

    return _coconut_tail_call_of((bind))(_Action(allocate(acquire, free)), (_coconut_lambda_0))  #459 (line in Coconut source)


# Connecting conduits:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketP)  #449 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #467 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #467 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #467 (line in Coconut source)
_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #467 (line in Coconut source)

@_coconut_tco  #475 (line in Coconut source)
def fuse(  #467 (line in Coconut source)
    source: ConduitT[_coconut_typevar_A_0, _coconut_typevar_B_0, T.Any],  #468 (line in Coconut source)
    sink: ConduitT[_coconut_typevar_B_0, _coconut_typevar_C_0, _coconut_typevar_R_8]  #469 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_0, _coconut_typevar_C_0, _coconut_typevar_R_8]:  #470 (line in Coconut source)
    """
    (.|) :: Monad m => ConduitT a b m () -> ConduitT b c m r -> ConduitT a c m r
    fuse = (.|) = (=$=) = ($=) = (=$)
    -- what source yields is what sink awaits. It all finishes when sink does.
    """  #475 (line in Coconut source)
    return _coconut_tail_call_of(asConduit(sink).after)(source)  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuse)  #467 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #479 (line in Coconut source)
_coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #479 (line in Coconut source)

@_coconut_tco  #487 (line in Coconut source)
def connect(  #479 (line in Coconut source)
    source: ConduitT[T.Any, _coconut_typevar_A_1, T.Any],  #480 (line in Coconut source)
    sink: ConduitT[_coconut_typevar_A_1, T.Any, _coconut_typevar_R_9]  #481 (line in Coconut source)
    ) -> T.Any:  #482 (line in Coconut source)
    """
    connect :: Monad m => ConduitT () a m () -> ConduitT a Void m r -> m r
    connect = ($$)
    -- runConduit(source .| sink)
    """  #487 (line in Coconut source)
    return _coconut_tail_call_of(runConduit)(fuse(source, sink))  #488 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #479 (line in Coconut source)


_coconut_op_U2e_U7c = _coconut_op_U3d_U24_U3d = _coconut_op_U24_U3d = _coconut_op_U3d_U24 = fuse  #497 (line in Coconut source)
_coconut_op_U24_U24 = connect  #498 (line in Coconut source)


def _fused_with(finish: T.Any, source: _C, sink: _C) -> _C:  #501 (line in Coconut source)
    return _Under(  #501 (line in Coconut source)
        sink, _Fused(source, (), nothing, finish))  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fused_with)  #501 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #506 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #506 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #506 (line in Coconut source)
_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #506 (line in Coconut source)
_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #506 (line in Coconut source)

@_coconut_tco  #513 (line in Coconut source)
def fuseBothMaybe(  #506 (line in Coconut source)
    source: ConduitT[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_R_10],  #507 (line in Coconut source)
    sink: ConduitT[_coconut_typevar_B_1, _coconut_typevar_C_1, _coconut_typevar_S_4]  #508 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_2, _coconut_typevar_C_1, (_coconut.typing.Tuple[Maybe[_coconut_typevar_R_10], _coconut_typevar_S_4])]:  #509 (line in Coconut source)
    """
    fuseBothMaybe :: Monad m => ConduitT a b m r1 -> ConduitT b c m r2 -> ConduitT a c m (Maybe r1, r2)
    -- fuse, with source's result as well if it finished
    """  #513 (line in Coconut source)
    return _coconut_tail_call_of(_fused_with)(  #514 (line in Coconut source)
        lambda result, _rest, _leftovers, ended: _Return((ended, result)), source, sink)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseBothMaybe)  #506 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #519 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #519 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #519 (line in Coconut source)
_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #519 (line in Coconut source)
_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #519 (line in Coconut source)

@_coconut_tco  #527 (line in Coconut source)
def fuseBoth(  #519 (line in Coconut source)
    source: ConduitT[_coconut_typevar_A_3, _coconut_typevar_B_2, _coconut_typevar_R_11],  #520 (line in Coconut source)
    sink: ConduitT[_coconut_typevar_B_2, _coconut_typevar_C_2, _coconut_typevar_S_5]  #521 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_3, _coconut_typevar_C_2, (_coconut.typing.Tuple[_coconut_typevar_R_11, _coconut_typevar_S_5])]:  #522 (line in Coconut source)
    """
    fuseBoth :: Monad m => ConduitT a b m r1 -> ConduitT b c m r2 -> ConduitT a c m (r1, r2)
    -- fuse, with source's result as well: it's run to its end, even if sink
    --  finishes before that
    """  #527 (line in Coconut source)
    return _coconut_tail_call_of(_fused_with)(  #528 (line in Coconut source)
        lambda result, rest, _leftovers, ended: _result_of(rest, ended).__fmap__(  #529 (line in Coconut source)
            lambda x: (x, result)),  #530 (line in Coconut source)
        source,  #532 (line in Coconut source)
        sink)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseBoth)  #519 (line in Coconut source)


if TYPE_CHECKING:  #537 (line in Coconut source)
    def _result_of(source: _C, ended: Maybe[T.Any]) -> _C:  #537 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #539 (line in Coconut source)
        if _coconut.isinstance(ended, Just):  #539 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(ended))[0]  #539 (line in Coconut source)
            return _Return(x)  #539 (line in Coconut source)
        return _Under(source, _For(const(_done)))  #540 (line in Coconut source)


else:  #537 (line in Coconut source)
    @_coconut_match_params('2 source, ended', {"source": '_C', "ended": 'Maybe[T.Any]', "return": '_C'})  #537 (line in Coconut source)
    def _result_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #537 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #537 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #537 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #537 (line in Coconut source)
        if not _coconut_match_check_2:  #539 (line in Coconut source)
            if _coconut_match_args_len == 2:  #539 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #539 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #539 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Just, 'Just', 1)  # type: _coconut_matched_fields  #539 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #539 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_36[0]  #539 (line in Coconut source)
                        if not _coconut_match_kwargs:  #539 (line in Coconut source)
                            _coconut_match_check_2 = True  #539 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #539 (line in Coconut source)
                        _coconut_match_check_2 = None  #539 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_35, Just, 'Just', 1, ())  #539 (line in Coconut source)
            if _coconut_match_check_2:  #539 (line in Coconut source)
                x = _coconut_match_set_name_x  #539 (line in Coconut source)

                return _Return(x)  #539 (line in Coconut source)

        if not _coconut_match_check_2:  #540 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("source" not in _coconut_match_kwargs):  #540 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_args[0]  #540 (line in Coconut source)
                if not _coconut_match_kwargs:  #540 (line in Coconut source)
                    _coconut_match_check_2 = True  #540 (line in Coconut source)
            if _coconut_match_check_2:  #540 (line in Coconut source)
                source = _coconut_match_set_name_source  #540 (line in Coconut source)

                return _Under(source, _For(const(_done)))  #540 (line in Coconut source)



        if not _coconut_match_check_2:  #537 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #537 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #543 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #543 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #543 (line in Coconut source)
_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #543 (line in Coconut source)

@_coconut_tco  #550 (line in Coconut source)
def fuseUpstream(  #543 (line in Coconut source)
    source: ConduitT[_coconut_typevar_A_4, _coconut_typevar_B_3, _coconut_typevar_R_12],  #544 (line in Coconut source)
    sink: ConduitT[_coconut_typevar_B_3, _coconut_typevar_C_3, T.Any]  #545 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_4, _coconut_typevar_C_3, _coconut_typevar_R_12]:  #546 (line in Coconut source)
    """
    fuseUpstream :: Monad m => ConduitT a b m r -> ConduitT b c m () -> ConduitT a c m r
    -- fuseBoth, with only source's result
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(fuseBoth(source, sink).__fmap__)(_coconut.operator.itemgetter((0)))  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseUpstream)  #543 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #554 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #554 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #554 (line in Coconut source)
_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #554 (line in Coconut source)

@_coconut_tco  #561 (line in Coconut source)
def fuseReturnLeftovers(  #554 (line in Coconut source)
    source: ConduitT[_coconut_typevar_A_5, _coconut_typevar_B_4, T.Any],  #555 (line in Coconut source)
    sink: ConduitT[_coconut_typevar_B_4, _coconut_typevar_C_4, _coconut_typevar_R_13]  #556 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_5, _coconut_typevar_C_4, (_coconut.typing.Tuple[_coconut_typevar_R_13, T.List[_coconut_typevar_B_4]])]:  #557 (line in Coconut source)
    """
    fuseReturnLeftovers :: Monad m => ConduitT a b m () -> ConduitT b c m r -> ConduitT a c m (r, [b])
    -- fuse, with whatever sink put back at the end
    """  #561 (line in Coconut source)
    return _coconut_tail_call_of(_fused_with)(  #562 (line in Coconut source)
        lambda result, _rest, leftovers, _ended: _Return((result, _cells(leftovers))),  #563 (line in Coconut source)
        source,  #564 (line in Coconut source)
        sink)  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseReturnLeftovers)  #554 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #569 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #569 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #569 (line in Coconut source)
_coconut_typevar_R_14 = _coconut.typing.TypeVar("_coconut_typevar_R_14", infer_variance=True)  #569 (line in Coconut source)

@_coconut_tco  #577 (line in Coconut source)
def fuseLeftovers(  #569 (line in Coconut source)
    func: _coconut.typing.Callable[[T.List[_coconut_typevar_B_5]], _coconut.typing.Iterable[_coconut_typevar_A_6]],  #570 (line in Coconut source)
    source: ConduitT[_coconut_typevar_A_6, _coconut_typevar_B_5, T.Any],  #571 (line in Coconut source)
    sink: ConduitT[_coconut_typevar_B_5, _coconut_typevar_C_5, _coconut_typevar_R_14]  #572 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_6, _coconut_typevar_C_5, _coconut_typevar_R_14]:  #573 (line in Coconut source)
    """
    fuseLeftovers :: Monad m => ([b] -> [a]) -> ConduitT a b m () -> ConduitT b c m r -> ConduitT a c m r
    -- fuse, where func makes what to put back from what sink put back
    """  #577 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #578 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #578 (line in Coconut source)
        if TYPE_CHECKING:  #578 (line in Coconut source)
            _coconut_match_set_name_result = _coconut.unmatched  #578 (line in Coconut source)
            _coconut_match_set_name_leftovers = _coconut.unmatched  #578 (line in Coconut source)
            result = _coconut.unmatched  #578 (line in Coconut source)
            leftovers = _coconut.unmatched  #578 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #579 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #578 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #578 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((result, leftovers))', _coconut_match_args, _coconut_match_kwargs)  #578 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_match_args[0]  #578 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_37) == 2)):  #578 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((result, leftovers))', _coconut_match_args, _coconut_match_kwargs)  #578 (line in Coconut source)
        _coconut_match_set_name_result = _coconut_match_temp_37[0]  #578 (line in Coconut source)
        _coconut_match_set_name_leftovers = _coconut_match_temp_37[1]  #578 (line in Coconut source)
        if _coconut_match_kwargs:  #578 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((result, leftovers))', _coconut_match_args, _coconut_match_kwargs)  #578 (line in Coconut source)
        result = _coconut_match_set_name_result  #578 (line in Coconut source)
        leftovers = _coconut_match_set_name_leftovers  #578 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #578 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((result, leftovers))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #578 (line in Coconut source)
        return (_Under(  #579 (line in Coconut source)
                _in_order(_Leftover, list(reversed(list(func(leftovers))))),  #580 (line in Coconut source)
                _Then(lambda _: _Return(result))))  #581 (line in Coconut source)

    return _coconut_tail_call_of((bind))(fuseReturnLeftovers(source, sink), (_coconut_lambda_1))  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fuseLeftovers)  #569 (line in Coconut source)


def _cells(linked: T.Any) -> T.List[T.Any]:  #586 (line in Coconut source)
    return list(unfold(lambda cell: cell or None, linked))  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cells)  #586 (line in Coconut source)


def _in_order(func: _coconut.typing.Callable[[T.Any], _C], xs: T.Any) -> _C:  #589 (line in Coconut source)
    """func on each of xs, which can be any iterable."""  #590 (line in Coconut source)
    # every run of the conduit starts from the beginning, so an iterator is
    #  shared with a tee object, which is never advanced itself
    shared = _tee(xs, 1)[0] if iter(xs) is xs else xs  #593 (line in Coconut source)
    return _Under(_done, _Then(lambda _: _each(func, _tee(shared, 1)[0])))  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #589 (line in Coconut source)


def _each(func: _coconut.typing.Callable[[T.Any], _C], start: T.Any) -> _C:  #597 (line in Coconut source)
    _coconut_match_to_0 = _copy(start)  #598 (line in Coconut source)
    _coconut_match_check_3 = False  #598 (line in Coconut source)
    if TYPE_CHECKING:  #598 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #598 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #598 (line in Coconut source)
        x = _coconut.unmatched  #598 (line in Coconut source)
        rest = _coconut.unmatched  #598 (line in Coconut source)
    if (not TYPE_CHECKING and _coconut_type(_coconut_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_0, "ndim", 1) != 0)):  #598 (line in Coconut source)
        _coconut_match_temp_38 = _coconut.iter(_coconut_match_to_0)  #598 (line in Coconut source)
        _coconut_match_temp_39 = _coconut.tuple(_coconut.itertools.islice(_coconut_match_temp_38, 1))  #598 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_39) >= 1:  #598 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_39[0]  #598 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_38  #598 (line in Coconut source)
            _coconut_match_check_3 = True  #598 (line in Coconut source)
    if _coconut_match_check_3:  #598 (line in Coconut source)
        x = _coconut_match_set_name_x  #598 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #598 (line in Coconut source)
    if _coconut_match_check_3:  #598 (line in Coconut source)
        return _Under(func(x), _Then(lambda _: _each(func, _tee(rest, 1)[0])))  #599 (line in Coconut source)
    return _done  #600 (line in Coconut source)


# Running part of a source, and then going on with the rest:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #597 (line in Coconut source)


_coconut_typevar_I_10 = _coconut.typing.TypeVar("_coconut_typevar_I_10", infer_variance=True)  #606 (line in Coconut source)
_coconut_typevar_O_10 = _coconut.typing.TypeVar("_coconut_typevar_O_10", infer_variance=True)  #606 (line in Coconut source)
_coconut_typevar_R_15 = _coconut.typing.TypeVar("_coconut_typevar_R_15", infer_variance=True)  #606 (line in Coconut source)
if TYPE_CHECKING:  #606 (line in Coconut source)
    class _coconut_data_fields_SealedConduitT(_coconut.typing.Tuple['ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]):  #606 (line in Coconut source)
        __match_args__ = ('conduit',)  #606 (line in Coconut source)
        def __new__(cls, conduit: 'ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]'):  #606 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #606 (line in Coconut source)
        @_coconut.property  #606 (line in Coconut source)
        def conduit(self) -> 'ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]':  #606 (line in Coconut source)
            raise _coconut.NotImplementedError()  #606 (line in Coconut source)
else:  #606 (line in Coconut source)
    class _coconut_data_fields_SealedConduitT(_coconut.NamedTuple("SealedConduitT", [("conduit", 'ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]')]), _coconut.typing.Generic[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]):  #606 (line in Coconut source)
        __slots__ = ()  #606 (line in Coconut source)
class SealedConduitT(_coconut_data_fields_SealedConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15], _coconut.typing.Generic[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]):  #606 (line in Coconut source)
    """
    newtype SealedConduitT i o m r
    -- what's left of a conduit that has been run in part
    """  #610 (line in Coconut source)
    __slots__ = ()  #606 (line in Coconut source)
    _coconut_is_data = True  #606 (line in Coconut source)
    __match_args__ = ('conduit',)  #606 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #606 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #606 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #606 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #606 (line in Coconut source)
    def __eq__(self, other):  #606 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #606 (line in Coconut source)
    def __hash__(self):  #606 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #606 (line in Coconut source)
    if not TYPE_CHECKING:  #606 (line in Coconut source)
        conduit: ConduitT[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_R_15]  #606 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #606 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #606 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #606 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #606 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #606 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conduit,) = _coconut.data_field_getters(1)  #606 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #606 (line in Coconut source)

    def __repr__(self) -> str:  #611 (line in Coconut source)
        return "<SealedConduitT>"  #611 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('conduit',))  #611 (line in Coconut source)

_coconut_typevar_I_11 = _coconut.typing.TypeVar("_coconut_typevar_I_11", infer_variance=True)  #614 (line in Coconut source)
_coconut_typevar_O_11 = _coconut.typing.TypeVar("_coconut_typevar_O_11", infer_variance=True)  #614 (line in Coconut source)
_coconut_typevar_R_16 = _coconut.typing.TypeVar("_coconut_typevar_R_16", infer_variance=True)  #614 (line in Coconut source)

def sealConduitT(p: ConduitT[_coconut_typevar_I_11, _coconut_typevar_O_11, _coconut_typevar_R_16]) -> SealedConduitT[_coconut_typevar_I_11, _coconut_typevar_O_11, _coconut_typevar_R_16]:  #614 (line in Coconut source)
    """
    sealConduitT :: ConduitT i o m r -> SealedConduitT i o m r
    """  #617 (line in Coconut source)
    return SealedConduitT(asConduit(p))  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sealConduitT)  #614 (line in Coconut source)


_coconut_typevar_I_12 = _coconut.typing.TypeVar("_coconut_typevar_I_12", infer_variance=True)  #621 (line in Coconut source)
_coconut_typevar_O_12 = _coconut.typing.TypeVar("_coconut_typevar_O_12", infer_variance=True)  #621 (line in Coconut source)
_coconut_typevar_R_17 = _coconut.typing.TypeVar("_coconut_typevar_R_17", infer_variance=True)  #621 (line in Coconut source)

def unsealConduitT(p: SealedConduitT[_coconut_typevar_I_12, _coconut_typevar_O_12, _coconut_typevar_R_17]) -> ConduitT[_coconut_typevar_I_12, _coconut_typevar_O_12, _coconut_typevar_R_17]:  #621 (line in Coconut source)
    """
    unsealConduitT :: Monad m => SealedConduitT i o m r -> ConduitT i o m r
    """  #624 (line in Coconut source)
    return p.conduit  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsealConduitT)  #621 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #628 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #628 (line in Coconut source)
_coconut_typevar_R_18 = _coconut.typing.TypeVar("_coconut_typevar_R_18", infer_variance=True)  #628 (line in Coconut source)

@_coconut_tco  #636 (line in Coconut source)
def connectResumeConduit(  #628 (line in Coconut source)
    source: SealedConduitT[_coconut_typevar_A_7, _coconut_typevar_B_6, T.Any],  #629 (line in Coconut source)
    sink: ConduitT[_coconut_typevar_B_6, T.Any, _coconut_typevar_R_18]  #630 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_7, T.Any, (_coconut.typing.Tuple[SealedConduitT[_coconut_typevar_A_7, _coconut_typevar_B_6, T.Any], _coconut_typevar_R_18])]:  #631 (line in Coconut source)
    """
    connectResumeConduit :: Monad m => SealedConduitT a b m () -> ConduitT b Void m r -> ConduitT a Void m (SealedConduitT a b m (), r)
    connectResumeConduit = (=$$++)
    -- fuse, with what's left of source
    """  #636 (line in Coconut source)
    @_coconut_tco  #637 (line in Coconut source)
    def _coconut_where_at_end_0(result, rest, leftovers, ended):  #638 (line in Coconut source)
        again = _Return(ended.x) if (isinstance)(ended, Just) else rest  #639 (line in Coconut source)
        left = (  #640 (line in Coconut source)
            (bind)(_in_order(_Yield, _cells(leftovers)), const(again))  #641 (line in Coconut source)
            if leftovers  #642 (line in Coconut source)
            else again)  #643 (line in Coconut source)
        return _coconut_tail_call_of(_Return)((SealedConduitT(left), result))  #645 (line in Coconut source)



    return _coconut_tail_call_of(_fused_with)(_coconut_where_at_end_0, source.conduit, sink)  #637 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectResumeConduit)  #628 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #648 (line in Coconut source)
_coconut_typevar_R_19 = _coconut.typing.TypeVar("_coconut_typevar_R_19", infer_variance=True)  #648 (line in Coconut source)

@_coconut_tco  #656 (line in Coconut source)
def connectResume(  #648 (line in Coconut source)
    source: SealedConduitT[T.Any, _coconut_typevar_A_8, T.Any],  #649 (line in Coconut source)
    sink: ConduitT[_coconut_typevar_A_8, T.Any, _coconut_typevar_R_19]  #650 (line in Coconut source)
    ) -> T.Any:  #651 (line in Coconut source)
    """
    connectResume :: Monad m => SealedConduitT () a m () -> ConduitT a Void m r -> m (SealedConduitT () a m (), r)
    connectResume = ($$++)
    -- connect, with what's left of source
    """  #656 (line in Coconut source)
    return _coconut_tail_call_of(runConduit)(connectResumeConduit(source, sink))  #657 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectResume)  #648 (line in Coconut source)


_coconut_op_U24_U24_U2b_U2b = connectResume  #668 (line in Coconut source)
_coconut_op_U3d_U24_U24_U2b_U2b = connectResumeConduit  #669 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def _coconut_op_U24_U24_U2b(source: ConduitT[T.Any, T.Any, T.Any],  #673 (line in Coconut source)
    sink: ConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #674 (line in Coconut source)
    """
    ($$+) :: Monad m => ConduitT () a m () -> ConduitT a Void m b -> m (SealedConduitT () a m (), b)
    -- connect, with what's left of source, to go on from with $$++ or $$+-
    """  #678 (line in Coconut source)
    return _coconut_tail_call_of(connectResume)(sealConduitT(source), sink)  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U24_U2b)  #672 (line in Coconut source)


@_coconut_tco  #682 (line in Coconut source)
def _coconut_op_U24_U24_U2b_U2d(source: SealedConduitT[T.Any, T.Any, T.Any],  #683 (line in Coconut source)
    sink: ConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #684 (line in Coconut source)
    """
    ($$+-) :: Monad m => SealedConduitT () a m () -> ConduitT a Void m b -> m b
    -- connects what was left of a source for the last time
    """  #688 (line in Coconut source)
    return _coconut_tail_call_of(connect)(source.conduit, sink)  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U24_U2b_U2d)  #682 (line in Coconut source)


def _coconut_op_U24_U3d_U2b(source: SealedConduitT[T.Any, T.Any, T.Any],  #693 (line in Coconut source)
    p: ConduitT[T.Any, T.Any, T.Any]) -> SealedConduitT[T.Any, T.Any, T.Any]:  #694 (line in Coconut source)
    """
    ($=+) :: Monad m => SealedConduitT () a m () -> ConduitT a b m () -> SealedConduitT () b m ()
    -- fuse, for what's left of a source
    """  #698 (line in Coconut source)
    return SealedConduitT(fuse(source.conduit, p))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U24_U3d_U2b)  #692 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def _coconut_op_U3d_U24_U24_U2b(source: ConduitT[T.Any, T.Any, T.Any],  #703 (line in Coconut source)
    sink: ConduitT[T.Any, T.Any, T.Any]) -> ConduitT[T.Any, T.Any, T.Any]:  #704 (line in Coconut source)
    """
    (=$$+) :: Monad m => ConduitT a b m () -> ConduitT b Void m r -> ConduitT a Void m (SealedConduitT a b m (), r)
    -- fuse, with what's left of source, to go on from with =$$++ or =$$+-
    """  #708 (line in Coconut source)
    return _coconut_tail_call_of(connectResumeConduit)(sealConduitT(source), sink)  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U24_U24_U2b)  #702 (line in Coconut source)


@_coconut_tco  #712 (line in Coconut source)
def _coconut_op_U3d_U24_U24_U2b_U2d(source: SealedConduitT[T.Any, T.Any, T.Any],  #713 (line in Coconut source)
    sink: ConduitT[T.Any, T.Any, T.Any]) -> ConduitT[T.Any, T.Any, T.Any]:  #714 (line in Coconut source)
    """
    (=$$+-) :: Monad m => SealedConduitT i o m () -> ConduitT o Void m r -> ConduitT i Void m r
    """  #717 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(source.conduit, sink)  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U24_U24_U2b_U2d)  #712 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def unconsM(source: SealedConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #721 (line in Coconut source)
    """
    unconsM :: Monad m => SealedConduitT () o m () -> m (Maybe (o, SealedConduitT () o m ()))
    -- the first output, and what's left after it
    """  #725 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda e: Just(e.x) if (isinstance)(e, Right) else nothing, unconsEitherM(source))  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unconsM)  #721 (line in Coconut source)


@_coconut_tco  #729 (line in Coconut source)
def unconsEitherM(source: SealedConduitT[T.Any, T.Any, T.Any]) -> T.Any:  #729 (line in Coconut source)
    """
    unconsEitherM :: Monad m => SealedConduitT () o m r -> m (Either r (o, SealedConduitT () o m r))
    -- unconsM, with the source's result if it has ended
    """  #733 (line in Coconut source)
    if TYPE_CHECKING:  #734 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((x, SealedConduitT(rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #736 (line in Coconut source)
    else:  #734 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #734 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #734 (line in Coconut source)
            if TYPE_CHECKING:  #734 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #734 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #734 (line in Coconut source)
                x = _coconut.unmatched  #736 (line in Coconut source)
                rest = _coconut.unmatched  #736 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #736 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #734 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #734 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #734 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_args[0]  #734 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_40, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_40) == 2)):  #734 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #734 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_40[0]  #734 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_40[1]  #734 (line in Coconut source)
            if _coconut_match_kwargs:  #734 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #734 (line in Coconut source)
            x = _coconut_match_set_name_x  #734 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #734 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #734 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #734 (line in Coconut source)
            return (x, SealedConduitT(rest))  #736 (line in Coconut source)

    return _coconut_tail_call_of(runConduit)(  #734 (line in Coconut source)
        _next_output(source.conduit).__fmap__(  #735 (line in Coconut source)
            _coconut_lambda_partial(fmap, ((lambda _coconut_lambda_arg_0: ([((x, SealedConduitT(rest))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))))  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unconsEitherM)  #729 (line in Coconut source)


def _next_output(source: _C) -> ConduitT[T.Any, T.Any, Either[T.Any, (_coconut.typing.Tuple[T.Any, _C])]]:  #741 (line in Coconut source)
    """Runs a source, which gets no input, until it yields."""  #742 (line in Coconut source)
    if TYPE_CHECKING:  #744 (line in Coconut source)
        @_coconut_tco  #744 (line in Coconut source)
        def _coconut_where_as_either_0(stepped: Stepped[T.Any, T.Any, T.Any]) -> Either[T.Any, (_coconut.typing.Tuple[T.Any, _C])]:  #744 (line in Coconut source)

            if _coconut.isinstance(stepped, Finished):  #746 (line in Coconut source)
                _coconut_case_x_3 = stepped.result  #746 (line in Coconut source)
                return Left(_coconut_case_x_3)  #746 (line in Coconut source)
            if _coconut.isinstance(stepped, Yielded):  #747 (line in Coconut source)
                _coconut_case_x_4 = stepped.x  #747 (line in Coconut source)
                rest = stepped.rest  #747 (line in Coconut source)
                return Right((_coconut_case_x_4, rest))  #747 (line in Coconut source)
            raise AssertionError("a source that's fused has all of its input")  #749 (line in Coconut source)


    # Changing conduits:


    else:  #744 (line in Coconut source)
        @_coconut_tco  #744 (line in Coconut source)
        @_coconut_match_params('1 stepped', {"stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": 'Either[T.Any, (_coconut.typing.Tuple[T.Any, _C])]'}, closure={"Stepped": lambda: Stepped, "T": lambda: T, "Either": lambda: Either, "_coconut": lambda: _coconut, "_C": lambda: _C})  #744 (line in Coconut source)
        def _coconut_where_as_either_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #744 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #744 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #744 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #744 (line in Coconut source)
            if not _coconut_match_check_4:  #746 (line in Coconut source)
                if _coconut_match_args_len == 1:  #746 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #746 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, Finished):  #746 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Finished and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, Finished, 'Finished', 1)  #746 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #746 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_42[0]  #746 (line in Coconut source)
                            if not _coconut_match_kwargs:  #746 (line in Coconut source)
                                _coconut_match_check_4 = True  #746 (line in Coconut source)
                if _coconut_match_check_4:  #746 (line in Coconut source)
                    x = _coconut_match_set_name_x  #746 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(x)  #746 (line in Coconut source)

            if not _coconut_match_check_4:  #747 (line in Coconut source)
                if _coconut_match_args_len == 1:  #747 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #747 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, Yielded):  #747 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Yielded and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, Yielded, 'Yielded', 2)  #747 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #747 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_44[0]  #747 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_44[1]  #747 (line in Coconut source)
                            if not _coconut_match_kwargs:  #747 (line in Coconut source)
                                _coconut_match_check_4 = True  #747 (line in Coconut source)
                if _coconut_match_check_4:  #747 (line in Coconut source)
                    x = _coconut_match_set_name_x  #747 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #747 (line in Coconut source)

                    return _coconut_tail_call_of(Right)((x, rest))  #747 (line in Coconut source)

            if not _coconut_match_check_4:  #748 (line in Coconut source)
                if _coconut_match_args_len == 1:  #748 (line in Coconut source)
                    if not _coconut_match_kwargs:  #748 (line in Coconut source)
                        _coconut_match_check_4 = True  #748 (line in Coconut source)
                if _coconut_match_check_4:  #748 (line in Coconut source)

                    raise AssertionError("a source that's fused has all of its input")  #749 (line in Coconut source)






            if _coconut_match_check_4 is False:  #744 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def as_either', _coconut_match_args, _coconut_match_kwargs)  #744 (line in Coconut source)




    return _Under(step(fuse(_done, source)), _Then(_coconut_base_compose(_coconut_where_as_either_0, (_Return, 0, False))))  #743 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_output)  #741 (line in Coconut source)


_coconut_typevar_I_13 = _coconut.typing.TypeVar("_coconut_typevar_I_13", infer_variance=True)  #755 (line in Coconut source)
_coconut_typevar_O_13 = _coconut.typing.TypeVar("_coconut_typevar_O_13", infer_variance=True)  #755 (line in Coconut source)
_coconut_typevar_R_20 = _coconut.typing.TypeVar("_coconut_typevar_R_20", infer_variance=True)  #755 (line in Coconut source)

@_coconut_tco  #761 (line in Coconut source)
def transPipe(nat: _coconut.typing.Callable[[T.Any], T.Any], p: ConduitT[_coconut_typevar_I_13, _coconut_typevar_O_13, _coconut_typevar_R_20]) -> ConduitT[_coconut_typevar_I_13, _coconut_typevar_O_13, _coconut_typevar_R_20]:  #755 (line in Coconut source)
    """
    transPipe :: Monad m => (forall a. m a -> n a) -> ConduitT i o m r -> ConduitT i o n r
    -- changes the inner monad (as hoist does). nat is run once for each part of
    --  the conduit between two awaits or yields, so one that starts a State
    --  starts it anew each time; use Data.Conduit.Lift for that.
    """  #761 (line in Coconut source)
    return _coconut_tail_call_of(through)(nat, _coconut_partial(proceed, ident, _coconut_partial(transPipe, nat)), p)  #762 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transPipe)  #755 (line in Coconut source)


_coconut_typevar_I_14 = _coconut.typing.TypeVar("_coconut_typevar_I_14", infer_variance=True)  #765 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #765 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #765 (line in Coconut source)
_coconut_typevar_R_21 = _coconut.typing.TypeVar("_coconut_typevar_R_21", infer_variance=True)  #765 (line in Coconut source)

def mapOutput(func: _coconut.typing.Callable[[_coconut_typevar_A_9], _coconut_typevar_B_7], p: ConduitT[_coconut_typevar_I_14, _coconut_typevar_A_9, _coconut_typevar_R_21]) -> ConduitT[_coconut_typevar_I_14, _coconut_typevar_B_7, _coconut_typevar_R_21]:  #765 (line in Coconut source)
    """
    mapOutput :: Monad m => (o1 -> o2) -> ConduitT i o1 m r -> ConduitT i o2 m r
    """  #768 (line in Coconut source)
    return _Under(p, _For(_coconut_base_compose(func, (_Yield, 0, False))))  #769 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapOutput)  #765 (line in Coconut source)


_coconut_typevar_I_15 = _coconut.typing.TypeVar("_coconut_typevar_I_15", infer_variance=True)  #772 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #772 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #772 (line in Coconut source)
_coconut_typevar_R_22 = _coconut.typing.TypeVar("_coconut_typevar_R_22", infer_variance=True)  #772 (line in Coconut source)

def mapOutputMaybe(  #772 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_10], Maybe[_coconut_typevar_B_8]],  #773 (line in Coconut source)
    p: ConduitT[_coconut_typevar_I_15, _coconut_typevar_A_10, _coconut_typevar_R_22]  #774 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_I_15, _coconut_typevar_B_8, _coconut_typevar_R_22]:  #775 (line in Coconut source)
    """
    mapOutputMaybe :: Monad m => (o1 -> Maybe o2) -> ConduitT i o1 m r -> ConduitT i o2 m r
    -- leaves out the outputs that func gives Nothing for
    """  #779 (line in Coconut source)
    return _Under(p, _For(_coconut_base_compose(func, (_coconut_partial(_maybe_do, _Yield), 0, False))))  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapOutputMaybe)  #772 (line in Coconut source)


if TYPE_CHECKING:  #783 (line in Coconut source)
    @_coconut_tco  #783 (line in Coconut source)
    def _maybe_do(func: _coconut.typing.Callable[[T.Any], _C], x: Maybe[T.Any]) -> _C:  #783 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #785 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #785 (line in Coconut source)
            _coconut_case_x_5 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #785 (line in Coconut source)
            return func(_coconut_case_x_5)  #785 (line in Coconut source)
        return _done  #786 (line in Coconut source)


else:  #783 (line in Coconut source)
    @_coconut_tco  #783 (line in Coconut source)
    @_coconut_match_params('2 func, x', {"func": '_coconut.typing.Callable[[T.Any], _C]', "x": 'Maybe[T.Any]', "return": '_C'})  #783 (line in Coconut source)
    def _maybe_do(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #783 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #783 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #783 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #783 (line in Coconut source)
        if not _coconut_match_check_5:  #785 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #785 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #785 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #785 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #785 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Just, 'Just', 1)  # type: _coconut_matched_fields  #785 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #785 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_46[0]  #785 (line in Coconut source)
                        if not _coconut_match_kwargs:  #785 (line in Coconut source)
                            _coconut_match_check_5 = True  #785 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #785 (line in Coconut source)
                        _coconut_match_check_5 = None  #785 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_45, Just, 'Just', 1, ())  #785 (line in Coconut source)
            if _coconut_match_check_5:  #785 (line in Coconut source)
                func = _coconut_match_set_name_func  #785 (line in Coconut source)
                x = _coconut_match_set_name_x  #785 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #785 (line in Coconut source)

        if not _coconut_match_check_5:  #786 (line in Coconut source)
            if _coconut_match_args_len == 2:  #786 (line in Coconut source)
                if not _coconut_match_kwargs:  #786 (line in Coconut source)
                    _coconut_match_check_5 = True  #786 (line in Coconut source)
            if _coconut_match_check_5:  #786 (line in Coconut source)

                return _done  #786 (line in Coconut source)



        if not _coconut_match_check_5:  #783 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _maybe_do', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_2)  #783 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #789 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #789 (line in Coconut source)
_coconut_typevar_O_14 = _coconut.typing.TypeVar("_coconut_typevar_O_14", infer_variance=True)  #789 (line in Coconut source)
_coconut_typevar_R_23 = _coconut.typing.TypeVar("_coconut_typevar_R_23", infer_variance=True)  #789 (line in Coconut source)

def mapInput(  #789 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_B_9],  #790 (line in Coconut source)
    back: _coconut.typing.Callable[[_coconut_typevar_B_9], Maybe[_coconut_typevar_A_11]],  #791 (line in Coconut source)
    p: ConduitT[_coconut_typevar_B_9, _coconut_typevar_O_14, _coconut_typevar_R_23]  #792 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_A_11, _coconut_typevar_O_14, _coconut_typevar_R_23]:  #793 (line in Coconut source)
    """
    mapInput :: Monad m => (i1 -> i2) -> (i2 -> Maybe i1) -> ConduitT i2 o m r -> ConduitT i1 o m r
    -- back is the inverse of func, for inputs that p puts back
    """  #797 (line in Coconut source)
    return _Under(p, _Feed(await_.__fmap__(_coconut_partial(fmap, func)), _coconut_base_compose(back, (_coconut_partial(_maybe_do, _Leftover), 0, False))))  #798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapInput)  #789 (line in Coconut source)


_coconut_typevar_O_15 = _coconut.typing.TypeVar("_coconut_typevar_O_15", infer_variance=True)  #801 (line in Coconut source)
_coconut_typevar_R_24 = _coconut.typing.TypeVar("_coconut_typevar_R_24", infer_variance=True)  #801 (line in Coconut source)

def mapInputM(  #801 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #802 (line in Coconut source)
    back: _coconut.typing.Callable[[T.Any], T.Any],  #803 (line in Coconut source)
    p: ConduitT[T.Any, _coconut_typevar_O_15, _coconut_typevar_R_24]  #804 (line in Coconut source)
    ) -> ConduitT[T.Any, _coconut_typevar_O_15, _coconut_typevar_R_24]:  #805 (line in Coconut source)
    """
    mapInputM :: Monad m => (i1 -> m i2) -> (i2 -> m (Maybe i1)) -> ConduitT i2 o m r -> ConduitT i1 o m r
    """  #808 (line in Coconut source)
    if TYPE_CHECKING:  #813 (line in Coconut source)
        @_coconut_tco  #813 (line in Coconut source)
        def _coconut_where_changed_0(x: Maybe[T.Any]) -> _C:  #813 (line in Coconut source)

            _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #815 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #815 (line in Coconut source)
                _coconut_case_x_6 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #815 (line in Coconut source)
                return _Action(func(_coconut_case_x_6)).__fmap__(Just)  #815 (line in Coconut source)
            return _Return(nothing)  #816 (line in Coconut source)


    else:  #813 (line in Coconut source)
        @_coconut_tco  #813 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Maybe[T.Any]', "return": '_C'}, closure={"Maybe": lambda: Maybe, "T": lambda: T, "_C": lambda: _C})  #813 (line in Coconut source)
        def _coconut_where_changed_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #813 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #813 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #813 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #813 (line in Coconut source)
            if not _coconut_match_check_6:  #815 (line in Coconut source)
                if _coconut_match_args_len == 1:  #815 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #815 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #815 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Just, 'Just', 1)  # type: _coconut_matched_fields  #815 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #815 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_48[0]  #815 (line in Coconut source)
                            if not _coconut_match_kwargs:  #815 (line in Coconut source)
                                _coconut_match_check_6 = True  #815 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #815 (line in Coconut source)
                            _coconut_match_check_6 = None  #815 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_47, Just, 'Just', 1, ())  #815 (line in Coconut source)
                if _coconut_match_check_6:  #815 (line in Coconut source)
                    x = _coconut_match_set_name_x  #815 (line in Coconut source)

                    return _coconut_tail_call_of(_Action(func(x)).__fmap__)(Just)  #815 (line in Coconut source)

            if not _coconut_match_check_6:  #816 (line in Coconut source)
                if _coconut_match_args_len == 1:  #816 (line in Coconut source)
                    if not _coconut_match_kwargs:  #816 (line in Coconut source)
                        _coconut_match_check_6 = True  #816 (line in Coconut source)
                if _coconut_match_check_6:  #816 (line in Coconut source)

                    return _Return(nothing)  #816 (line in Coconut source)



            if not _coconut_match_check_6:  #813 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def changed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_3)  #813 (line in Coconut source)




    return _Under(  #809 (line in Coconut source)
        p,  #810 (line in Coconut source)
        _Feed((bind)(await_, _coconut_where_changed_0), lambda x: (bind)(_Action(back(x)), _coconut_partial(_maybe_do, _Leftover))))  #811 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapInputM)  #801 (line in Coconut source)


_coconut_typevar_I_16 = _coconut.typing.TypeVar("_coconut_typevar_I_16", infer_variance=True)  #819 (line in Coconut source)
_coconut_typevar_O_16 = _coconut.typing.TypeVar("_coconut_typevar_O_16", infer_variance=True)  #819 (line in Coconut source)
_coconut_typevar_R_25 = _coconut.typing.TypeVar("_coconut_typevar_R_25", infer_variance=True)  #819 (line in Coconut source)

@_coconut_tco  #828 (line in Coconut source)
def catchC(  #819 (line in Coconut source)
    p: ConduitT[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_R_25],  #820 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], ConduitT[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_R_25]]  #821 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_R_25]:  #822 (line in Coconut source)
    """
    catchC :: (MonadUnliftIO m, Exception e) => ConduitT i o m r -> (e -> ConduitT i o m r) -> ConduitT i o m r
    -- goes on with handler if p raises an exception (but not if something else
    --  does, up- or downstream). As with catch, handler gets the exceptions of
    --  the type that its parameter is annotated with.
    """  #828 (line in Coconut source)
    return _coconut_tail_call_of(through)(  #829 (line in Coconut source)
        lambda action: _catch_type(  #830 (line in Coconut source)
            _handled_type(handler), fmap(Right, action), _coconut_base_compose(Left, (pure, 0, False))),  #831 (line in Coconut source)
        lambda tried: handler(tried.x) if (isinstance)(tried, Left) else proceed(  #833 (line in Coconut source)
            ident, _coconut_complex_partial(catchC, {1: handler}, 2, ()), tried.x),  #834 (line in Coconut source)
        p)  #836 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchC)  #819 (line in Coconut source)


_coconut_typevar_I_17 = _coconut.typing.TypeVar("_coconut_typevar_I_17", infer_variance=True)  #840 (line in Coconut source)
_coconut_typevar_O_17 = _coconut.typing.TypeVar("_coconut_typevar_O_17", infer_variance=True)  #840 (line in Coconut source)
_coconut_typevar_R_26 = _coconut.typing.TypeVar("_coconut_typevar_R_26", infer_variance=True)  #840 (line in Coconut source)

@_coconut_tco  #846 (line in Coconut source)
def handleC(  #840 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], ConduitT[_coconut_typevar_I_17, _coconut_typevar_O_17, _coconut_typevar_R_26]],  #841 (line in Coconut source)
    p: ConduitT[_coconut_typevar_I_17, _coconut_typevar_O_17, _coconut_typevar_R_26]  #842 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_I_17, _coconut_typevar_O_17, _coconut_typevar_R_26]:  #843 (line in Coconut source)
    """
    handleC :: (MonadUnliftIO m, Exception e) => (e -> ConduitT i o m r) -> ConduitT i o m r -> ConduitT i o m r
    """  #846 (line in Coconut source)
    return _coconut_tail_call_of(catchC)(p, handler)  #847 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleC)  #840 (line in Coconut source)


_coconut_typevar_I_18 = _coconut.typing.TypeVar("_coconut_typevar_I_18", infer_variance=True)  #850 (line in Coconut source)
_coconut_typevar_O_18 = _coconut.typing.TypeVar("_coconut_typevar_O_18", infer_variance=True)  #850 (line in Coconut source)
_coconut_typevar_R_27 = _coconut.typing.TypeVar("_coconut_typevar_R_27", infer_variance=True)  #850 (line in Coconut source)

@_coconut_tco  #857 (line in Coconut source)
def tryC(  #850 (line in Coconut source)
    p: ConduitT[_coconut_typevar_I_18, _coconut_typevar_O_18, _coconut_typevar_R_27],  #851 (line in Coconut source)
    exc_type: T.Any=Exception  #852 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_I_18, _coconut_typevar_O_18, Either[T.Any, _coconut_typevar_R_27]]:  #853 (line in Coconut source)
    """
    tryC :: (MonadUnliftIO m, Exception e) => ConduitT i o m r -> ConduitT i o m (Either e r)
    -- Left(e) if p raises an exc_type, as with try_
    """  #857 (line in Coconut source)
    return _coconut_tail_call_of(through)(  #858 (line in Coconut source)
        lambda action: _catch_type(exc_type, fmap(Right, action), _coconut_base_compose(Left, (pure, 0, False))),  #859 (line in Coconut source)
        lambda tried: _Return(tried) if (isinstance)(tried, Left) else proceed(  #860 (line in Coconut source)
            ident, _coconut_complex_partial(tryC, {1: exc_type}, 2, ()), tried.x),  #861 (line in Coconut source)
        p.__fmap__(Right))  #863 (line in Coconut source)


# Conduits next to each other:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryC)  #850 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #870 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #870 (line in Coconut source)

@_coconut_tco  #874 (line in Coconut source)
def zipSources(source1: Source[_coconut_typevar_A_12], source2: Source[_coconut_typevar_B_10]) -> Source[(_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut_typevar_B_10])]:  #870 (line in Coconut source)
    """
    zipSources :: Monad m => ConduitT () a m () -> ConduitT () b m () -> ConduitT () (a, b) m ()
    -- pairs of what each yields, until either of them ends
    """  #874 (line in Coconut source)
    return _coconut_tail_call_of(_zip_sources)(lambda x, y: (x, y), source1, source2)  #875 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipSources)  #870 (line in Coconut source)


@_coconut_tco  #878 (line in Coconut source)
def zipSourcesApp(funcs: Source[T.Any], source: Source[T.Any]) -> Source[T.Any]:  #878 (line in Coconut source)
    """
    zipSourcesApp :: Monad m => ConduitT () (a -> b) m () -> ConduitT () a m () -> ConduitT () b m ()
    """  #881 (line in Coconut source)
    return _coconut_tail_call_of(_zip_sources)(lambda func, x: func(x), funcs, source)  #882 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipSourcesApp)  #878 (line in Coconut source)


@_coconut_tco  #885 (line in Coconut source)
def _zip_sources(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], source1: _C, source2: _C) -> _C:  #885 (line in Coconut source)
    @_coconut_tco  #886 (line in Coconut source)
    def _coconut_where_first_0(output1):  #886 (line in Coconut source)
        if (isinstance)(output1, Left):  #889 (line in Coconut source)
            return _done  #888 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_next_output(source2), _coconut_partial(_coconut_where_second_0, output1.x))  #890 (line in Coconut source)


    @_coconut_match_params('1 _coconut_match_arg_0, output2')  #893 (line in Coconut source)
    def _coconut_where_second_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #893 (line in Coconut source)
        if TYPE_CHECKING:  #893 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #893 (line in Coconut source)
            _coconut_match_set_name_rest1 = _coconut.unmatched  #893 (line in Coconut source)
            _coconut_match_set_name_output2 = _coconut.unmatched  #893 (line in Coconut source)
            x = _coconut.unmatched  #893 (line in Coconut source)
            rest1 = _coconut.unmatched  #893 (line in Coconut source)
            output2 = _coconut.unmatched  #893 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #893 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #893 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("output2" in _coconut_match_kwargs))):  #893 (line in Coconut source)
            raise _coconut_FunctionMatchError('def second((x, rest1), output2)', _coconut_match_args, _coconut_match_kwargs)  #893 (line in Coconut source)
        _coconut_match_temp_49 = _coconut_match_args[0]  #893 (line in Coconut source)
        _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("output2")  #893 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_49, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_49) == 2)):  #893 (line in Coconut source)
            raise _coconut_FunctionMatchError('def second((x, rest1), output2)', _coconut_match_args, _coconut_match_kwargs)  #893 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_49[0]  #893 (line in Coconut source)
        _coconut_match_set_name_rest1 = _coconut_match_temp_49[1]  #893 (line in Coconut source)
        _coconut_match_set_name_output2 = _coconut_match_temp_50  #893 (line in Coconut source)
        if _coconut_match_kwargs:  #893 (line in Coconut source)
            raise _coconut_FunctionMatchError('def second((x, rest1), output2)', _coconut_match_args, _coconut_match_kwargs)  #893 (line in Coconut source)
        x = _coconut_match_set_name_x  #893 (line in Coconut source)
        rest1 = _coconut_match_set_name_rest1  #893 (line in Coconut source)
        output2 = _coconut_match_set_name_output2  #893 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #893 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def second((x, rest1), output2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #893 (line in Coconut source)

        _coconut_match_to_1 = output2  #894 (line in Coconut source)
        _coconut_match_check_7 = False  #894 (line in Coconut source)
        if TYPE_CHECKING:  #894 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #894 (line in Coconut source)
            _coconut_match_set_name_rest2 = _coconut.unmatched  #894 (line in Coconut source)
            y = _coconut.unmatched  #894 (line in Coconut source)
            rest2 = _coconut.unmatched  #894 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #894 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #894 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #894 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_temp_51[0]  #894 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_52, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_52) == 2):  #894 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_52[0]  #894 (line in Coconut source)
                    _coconut_match_set_name_rest2 = _coconut_match_temp_52[1]  #894 (line in Coconut source)
                    _coconut_match_check_7 = True  #894 (line in Coconut source)
        if _coconut_match_check_7:  #894 (line in Coconut source)
            y = _coconut_match_set_name_y  #894 (line in Coconut source)
            rest2 = _coconut_match_set_name_rest2  #894 (line in Coconut source)
        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #894 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Right((y, rest2)) in output2:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #894 (line in Coconut source)
        if _coconut_match_check_7:  #894 (line in Coconut source)
            return _Under(  #895 (line in Coconut source)
                _Yield(func(x, y)), _Then(lambda _: _zip_sources(func, rest1, rest2)))  #896 (line in Coconut source)
        return _done  #898 (line in Coconut source)


    if TYPE_CHECKING:  #893 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_second_0)  # type: ignore  #893 (line in Coconut source)
        def _coconut_where_second_0(_coconut_match_arg_0: _coconut.typing.Any, /, output2: _coconut.typing.Any): ...  #893 (line in Coconut source)


    return _coconut_tail_call_of((bind))(_next_output(source1), _coconut_where_first_0)  #886 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zip_sources)  #885 (line in Coconut source)


_coconut_typevar_I_19 = _coconut.typing.TypeVar("_coconut_typevar_I_19", infer_variance=True)  #901 (line in Coconut source)
_coconut_typevar_O_19 = _coconut.typing.TypeVar("_coconut_typevar_O_19", infer_variance=True)  #901 (line in Coconut source)

@_coconut_tco  #907 (line in Coconut source)
def zipConduitApp(  #901 (line in Coconut source)
    funcs: ConduitT[_coconut_typevar_I_19, _coconut_typevar_O_19, T.Any],  #902 (line in Coconut source)
    p: ConduitT[_coconut_typevar_I_19, _coconut_typevar_O_19, T.Any]  #903 (line in Coconut source)
    ) -> ConduitT[_coconut_typevar_I_19, _coconut_typevar_O_19, T.Any]:  #904 (line in Coconut source)
    """
    zipConduitApp :: Monad m => ConduitT i o m (x -> y) -> ConduitT i o m x -> ConduitT i o m y
    """  #907 (line in Coconut source)
    return _coconut_tail_call_of(_zip_conduits)(lambda func, x: func(x), funcs, p)  #908 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipConduitApp)  #901 (line in Coconut source)


_coconut_typevar_I_20 = _coconut.typing.TypeVar("_coconut_typevar_I_20", infer_variance=True)  #911 (line in Coconut source)
_coconut_typevar_R_28 = _coconut.typing.TypeVar("_coconut_typevar_R_28", infer_variance=True)  #911 (line in Coconut source)
_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #911 (line in Coconut source)

@_coconut_tco  #915 (line in Coconut source)
def zipSinks(sink1: Sink[_coconut_typevar_I_20, _coconut_typevar_R_28], sink2: Sink[_coconut_typevar_I_20, _coconut_typevar_S_6]) -> Sink[_coconut_typevar_I_20, (_coconut.typing.Tuple[_coconut_typevar_R_28, _coconut_typevar_S_6])]:  #911 (line in Coconut source)
    """
    zipSinks :: Monad m => ConduitT i Void m r -> ConduitT i Void m r' -> ConduitT i Void m (r, r')
    -- gives the same input to both sinks
    """  #915 (line in Coconut source)
    return _coconut_tail_call_of(_zip_conduits)(lambda x, y: (x, y), sink1, sink2)  #916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipSinks)  #911 (line in Coconut source)


@_coconut_tco  #919 (line in Coconut source)
def _zip_conduits(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], p1: _C, p2: _C) -> _C:  #919 (line in Coconut source)
    # (what one of them puts back is only for itself)
    return _coconut_tail_call_of((bind))(_until_await(fuse(_forward, p1)), (lambda stepped1: ((bind)(  #921 (line in Coconut source)
        _until_await(fuse(_forward, p2)),  #922 (line in Coconut source)
        (lambda stepped2: _zip_steps(func, stepped1, stepped2))))))  #923 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zip_conduits)  #919 (line in Coconut source)


if TYPE_CHECKING:  #927 (line in Coconut source)
    @_coconut_tco  #927 (line in Coconut source)
    def _zip_steps(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], stepped1: Stepped[T.Any, T.Any, T.Any], stepped2: Stepped[T.Any, T.Any, T.Any]) -> _C:  #927 (line in Coconut source)

        _coconut_case_item_0 = stepped1  #933 (line in Coconut source)
        _coconut_case_item_1 = stepped2  #933 (line in Coconut source)
        if _coconut.bool():  #933 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Finished)  #933 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Finished)  #933 (line in Coconut source)
            _coconut_case_x_7 = _coconut_case_item_0.result  #933 (line in Coconut source)
            y = _coconut_case_item_1.result  #933 (line in Coconut source)
            return _Return(func(_coconut_case_x_7, y))  #933 (line in Coconut source)
        return _await_with(lambda x:  #934 (line in Coconut source)
            ((bind)(  #936 (line in Coconut source)
            _go_on(stepped1, x),  #935 (line in Coconut source)
                (lambda next1: (bind)(_go_on(stepped2, x), (lambda next2: _zip_steps(func, next1, next2)))))))  #937 (line in Coconut source)


else:  #927 (line in Coconut source)
    @_coconut_tco  #927 (line in Coconut source)
    @_coconut_match_params('0 func, stepped1, stepped2', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "stepped1": 'Stepped[T.Any, T.Any, T.Any]', "stepped2": 'Stepped[T.Any, T.Any, T.Any]', "return": '_C'})  #927 (line in Coconut source)
    def _zip_steps(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #927 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #927 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #927 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #927 (line in Coconut source)
        if not _coconut_match_check_8:  #933 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #933 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #933 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1]  #933 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2]  #933 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_53, Finished)) and (_coconut.isinstance(_coconut_match_temp_54, Finished)):  #933 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Finished and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, Finished, 'Finished', 1)  #933 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is Finished and _coconut.len(_coconut_match_temp_54) == 1 else _coconut_match_data_fields(_coconut_match_temp_54, Finished, 'Finished', 1)  #933 (line in Coconut source)
                    if (_coconut_match_temp_55 is not None) and (_coconut_match_temp_56 is not None):  #933 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_55[0]  #933 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_56[0]  #933 (line in Coconut source)
                        if not _coconut_match_kwargs:  #933 (line in Coconut source)
                            _coconut_match_check_8 = True  #933 (line in Coconut source)
            if _coconut_match_check_8:  #933 (line in Coconut source)
                func = _coconut_match_set_name_func  #933 (line in Coconut source)
                x = _coconut_match_set_name_x  #933 (line in Coconut source)
                y = _coconut_match_set_name_y  #933 (line in Coconut source)

                return _Return(func(x, y))  #933 (line in Coconut source)

        if not _coconut_match_check_8:  #934 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("stepped1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("stepped2" in _coconut_match_kwargs)):  #934 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #934 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("stepped1")  #934 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("stepped2")  #934 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_57  #934 (line in Coconut source)
                _coconut_match_set_name_stepped1 = _coconut_match_temp_58  #934 (line in Coconut source)
                _coconut_match_set_name_stepped2 = _coconut_match_temp_59  #934 (line in Coconut source)
                if not _coconut_match_kwargs:  #934 (line in Coconut source)
                    _coconut_match_check_8 = True  #934 (line in Coconut source)
            if _coconut_match_check_8:  #934 (line in Coconut source)
                func = _coconut_match_set_name_func  #934 (line in Coconut source)
                stepped1 = _coconut_match_set_name_stepped1  #934 (line in Coconut source)
                stepped2 = _coconut_match_set_name_stepped2  #934 (line in Coconut source)

                return _coconut_tail_call_of(_await_with)(lambda x:  #934 (line in Coconut source)
                    ((bind)(  #936 (line in Coconut source)
                    _go_on(stepped1, x),  #935 (line in Coconut source)
                        (lambda next1: (bind)(_go_on(stepped2, x), (lambda next2: _zip_steps(func, next1, next2)))))))  #937 (line in Coconut source)



        if _coconut_match_check_8 is False:  #927 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zip_steps', _coconut_match_args, _coconut_match_kwargs)  #927 (line in Coconut source)




def _await_with(func: _coconut.typing.Callable[[Maybe[T.Any]], _C]) -> _C:  #942 (line in Coconut source)
    return _Under(_Await(), _Then(func))  #942 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_await_with)  #942 (line in Coconut source)


if TYPE_CHECKING:  #945 (line in Coconut source)
    @_coconut_tco  #945 (line in Coconut source)
    def _go_on(stepped: Stepped[T.Any, T.Any, T.Any], x: Maybe[T.Any]) -> _C:  #945 (line in Coconut source)

        if _coconut.isinstance(stepped, Awaited):  #947 (line in Coconut source)
            resume = stepped.resume  #947 (line in Coconut source)
            return _until_await(resume(x))  #947 (line in Coconut source)
        return _Return(stepped)  #948 (line in Coconut source)


else:  #945 (line in Coconut source)
    @_coconut_tco  #945 (line in Coconut source)
    @_coconut_match_params('0 stepped, x', {"stepped": 'Stepped[T.Any, T.Any, T.Any]', "x": 'Maybe[T.Any]', "return": '_C'})  #945 (line in Coconut source)
    def _go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #945 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #945 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #945 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #945 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #945 (line in Coconut source)
        if not _coconut_match_check_9:  #947 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #947 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #947 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #947 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #947 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Awaited):  #947 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is Awaited and _coconut.len(_coconut_match_temp_60) == 1 else _coconut_match_data_fields(_coconut_match_temp_60, Awaited, 'Awaited', 1)  #947 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_61  #947 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #947 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_62[0]  #947 (line in Coconut source)
                        if not _coconut_match_kwargs:  #947 (line in Coconut source)
                            _coconut_match_check_9 = True  #947 (line in Coconut source)
            if _coconut_match_check_9:  #947 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #947 (line in Coconut source)
                x = _coconut_match_set_name_x  #947 (line in Coconut source)

                return _coconut_tail_call_of(_until_await)(resume(x))  #947 (line in Coconut source)

        if not _coconut_match_check_9:  #948 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #948 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("stepped" not in _coconut_match_kwargs):  #948 (line in Coconut source)
                _coconut_match_set_name_stepped = _coconut_match_args[0]  #948 (line in Coconut source)
                if not _coconut_match_kwargs:  #948 (line in Coconut source)
                    _coconut_match_check_9 = True  #948 (line in Coconut source)
            if _coconut_match_check_9:  #948 (line in Coconut source)
                stepped = _coconut_match_set_name_stepped  #948 (line in Coconut source)

                return _Return(stepped)  #948 (line in Coconut source)



        if _coconut_match_check_9 is False:  #945 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _go_on', _coconut_match_args, _coconut_match_kwargs)  #945 (line in Coconut source)




def _until_await(p: _C) -> _C:  #951 (line in Coconut source)
    """step(p), but yields what p does until it awaits or finishes."""  #952 (line in Coconut source)
    if TYPE_CHECKING:  #954 (line in Coconut source)
        def _coconut_where_passed_on_0(stepped: Stepped[T.Any, T.Any, T.Any]) -> _C:  #954 (line in Coconut source)

            if _coconut.isinstance(stepped, Yielded):  #956 (line in Coconut source)
                x = stepped.x  #956 (line in Coconut source)
                rest = stepped.rest  #956 (line in Coconut source)
                return _Under(_Yield(x), _Then(lambda _: _until_await(rest)))  #956 (line in Coconut source)
            return _Return(stepped)  #957 (line in Coconut source)


    else:  #954 (line in Coconut source)
        @_coconut_match_params('0 stepped', {"stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": '_C'}, closure={"Stepped": lambda: Stepped, "T": lambda: T, "_C": lambda: _C})  #954 (line in Coconut source)
        def _coconut_where_passed_on_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #954 (line in Coconut source)

            _coconut_match_check_10 = False  # type: _coconut.bool  #954 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #954 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #954 (line in Coconut source)
            if not _coconut_match_check_10:  #956 (line in Coconut source)
                if _coconut_match_args_len == 1:  #956 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0]  #956 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_63, Yielded):  #956 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is Yielded and _coconut.len(_coconut_match_temp_63) == 2 else _coconut_match_data_fields(_coconut_match_temp_63, Yielded, 'Yielded', 2)  #956 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #956 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_64[0]  #956 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_64[1]  #956 (line in Coconut source)
                            if not _coconut_match_kwargs:  #956 (line in Coconut source)
                                _coconut_match_check_10 = True  #956 (line in Coconut source)
                if _coconut_match_check_10:  #956 (line in Coconut source)
                    x = _coconut_match_set_name_x  #956 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #956 (line in Coconut source)

                    return _Under(_Yield(x), _Then(lambda _: _until_await(rest)))  #956 (line in Coconut source)

            if not _coconut_match_check_10:  #957 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("stepped" in _coconut_match_kwargs)):  #957 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("stepped")  #957 (line in Coconut source)
                    _coconut_match_set_name_stepped = _coconut_match_temp_65  #957 (line in Coconut source)
                    if not _coconut_match_kwargs:  #957 (line in Coconut source)
                        _coconut_match_check_10 = True  #957 (line in Coconut source)
                if _coconut_match_check_10:  #957 (line in Coconut source)
                    stepped = _coconut_match_set_name_stepped  #957 (line in Coconut source)

                    return _Return(stepped)  #957 (line in Coconut source)



            if _coconut_match_check_10 is False:  #954 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def passed_on', _coconut_match_args, _coconut_match_kwargs)  #954 (line in Coconut source)




    return _Under(step(p), _Then(_coconut_where_passed_on_0))  #953 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_await)  #951 (line in Coconut source)


_forward: _C = awaitForever(_Yield)  #960 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #960 (line in Coconut source)


_coconut_typevar_O_20 = _coconut.typing.TypeVar("_coconut_typevar_O_20", infer_variance=True)  #963 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #971 (line in Coconut source)
if TYPE_CHECKING:  #963 (line in Coconut source)
    class _coconut_data_fields_ZipSource(_coconut.typing.Tuple['ConduitT[T.Any, _coconut_typevar_O_20, Unit]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_O_20]):  #963 (line in Coconut source)
        __match_args__ = ('getZipSource',)  #963 (line in Coconut source)
        def __new__(cls, getZipSource: 'ConduitT[T.Any, _coconut_typevar_O_20, Unit]'):  #963 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #963 (line in Coconut source)
        @_coconut.property  #963 (line in Coconut source)
        def getZipSource(self) -> 'ConduitT[T.Any, _coconut_typevar_O_20, Unit]':  #963 (line in Coconut source)
            raise _coconut.NotImplementedError()  #963 (line in Coconut source)
else:  #963 (line in Coconut source)
    class _coconut_data_fields_ZipSource(_coconut.NamedTuple("ZipSource", [("getZipSource", 'ConduitT[T.Any, _coconut_typevar_O_20, Unit]')]), _coconut.typing.Generic[_coconut_typevar_O_20]):  #963 (line in Coconut source)
        __slots__ = ()  #963 (line in Coconut source)
class ZipSource(_coconut_data_fields_ZipSource[_coconut_typevar_O_20], _coconut.typing.Generic[_coconut_typevar_O_20]):  #963 (line in Coconut source)
    """
    newtype ZipSource m o = ZipSource {getZipSource :: ConduitT () o m ()}
    -- an Applicative that combines what sources yield, until one of them ends
    """  #967 (line in Coconut source)
    __slots__ = ()  #963 (line in Coconut source)
    _coconut_is_data = True  #963 (line in Coconut source)
    __match_args__ = ('getZipSource',)  #963 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #963 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #963 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #963 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #963 (line in Coconut source)
    def __eq__(self, other):  #963 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #963 (line in Coconut source)
    def __hash__(self):  #963 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #963 (line in Coconut source)
    if not TYPE_CHECKING:  #963 (line in Coconut source)
        getZipSource: ConduitT[T.Any, _coconut_typevar_O_20, Unit]  #963 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #963 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #963 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #963 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #963 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #963 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #963 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getZipSource,) = _coconut.data_field_getters(1)  #963 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #963 (line in Coconut source)

    @staticmethod  #968 (line in Coconut source)
    def __pure__(x: T.Any) -> ZipSource[T.Any]:  #969 (line in Coconut source)
        return ZipSource(forever(_Yield(x)))  #969 (line in Coconut source)


    def __fmap__(  #971 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_O_20], _coconut_typevar_B_11]) -> ZipSource[_coconut_typevar_B_11]:  #972 (line in Coconut source)
        return ZipSource(  #971 (line in Coconut source)
            mapOutput(func, self.getZipSource))  #972 (line in Coconut source)


    def __ap__(self, other: ZipSource[T.Any]) -> ZipSource[T.Any]:  #975 (line in Coconut source)
        return ZipSource(zipSourcesApp(self.getZipSource, other.getZipSource))  #976 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getZipSource',))  #976 (line in Coconut source)

_coconut_typevar_I_21 = _coconut.typing.TypeVar("_coconut_typevar_I_21", infer_variance=True)  #979 (line in Coconut source)
_coconut_typevar_R_29 = _coconut.typing.TypeVar("_coconut_typevar_R_29", infer_variance=True)  #979 (line in Coconut source)
_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #988 (line in Coconut source)
if TYPE_CHECKING:  #979 (line in Coconut source)
    class _coconut_data_fields_ZipSink(_coconut.typing.Tuple['ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_21, _coconut_typevar_R_29]):  #979 (line in Coconut source)
        __match_args__ = ('getZipSink',)  #979 (line in Coconut source)
        def __new__(cls, getZipSink: 'ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]'):  #979 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #979 (line in Coconut source)
        @_coconut.property  #979 (line in Coconut source)
        def getZipSink(self) -> 'ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]':  #979 (line in Coconut source)
            raise _coconut.NotImplementedError()  #979 (line in Coconut source)
else:  #979 (line in Coconut source)
    class _coconut_data_fields_ZipSink(_coconut.NamedTuple("ZipSink", [("getZipSink", 'ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]')]), _coconut.typing.Generic[_coconut_typevar_I_21, _coconut_typevar_R_29]):  #979 (line in Coconut source)
        __slots__ = ()  #979 (line in Coconut source)
class ZipSink(_coconut_data_fields_ZipSink[_coconut_typevar_I_21, _coconut_typevar_R_29], _coconut.typing.Generic[_coconut_typevar_I_21, _coconut_typevar_R_29]):  #979 (line in Coconut source)
    """
    newtype ZipSink i m r = ZipSink {getZipSink :: ConduitT i Void m r}
    -- an Applicative that gives the same input to all of the sinks:
    --  ZipSink(sumC).__fmap__(curry(/)) <*> ZipSink(lengthC) is their average
    """  #984 (line in Coconut source)
    __slots__ = ()  #979 (line in Coconut source)
    _coconut_is_data = True  #979 (line in Coconut source)
    __match_args__ = ('getZipSink',)  #979 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #979 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #979 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #979 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #979 (line in Coconut source)
    def __eq__(self, other):  #979 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #979 (line in Coconut source)
    def __hash__(self):  #979 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #979 (line in Coconut source)
    if not TYPE_CHECKING:  #979 (line in Coconut source)
        getZipSink: ConduitT[_coconut_typevar_I_21, T.Any, _coconut_typevar_R_29]  #979 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #979 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #979 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #979 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #979 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #979 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #979 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getZipSink,) = _coconut.data_field_getters(1)  #979 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #979 (line in Coconut source)

    @staticmethod  #985 (line in Coconut source)
    def __pure__(x: T.Any) -> ZipSink[T.Any, T.Any]:  #986 (line in Coconut source)
        return ZipSink(_Return(x))  #986 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_R_29], _coconut_typevar_S_7]) -> ZipSink[_coconut_typevar_I_21, _coconut_typevar_S_7]:  #988 (line in Coconut source)
        return ZipSink(  #988 (line in Coconut source)
            self.getZipSink.__fmap__(func))  #989 (line in Coconut source)


    def __ap__(self, other: ZipSink[T.Any, T.Any]) -> ZipSink[T.Any, T.Any]:  #992 (line in Coconut source)
        return ZipSink(zipConduitApp(self.getZipSink, other.getZipSink))  #993 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getZipSink',))  #993 (line in Coconut source)

_coconut_typevar_I_22 = _coconut.typing.TypeVar("_coconut_typevar_I_22", infer_variance=True)  #996 (line in Coconut source)
_coconut_typevar_O_21 = _coconut.typing.TypeVar("_coconut_typevar_O_21", infer_variance=True)  #996 (line in Coconut source)
_coconut_typevar_R_30 = _coconut.typing.TypeVar("_coconut_typevar_R_30", infer_variance=True)  #996 (line in Coconut source)
_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #1005 (line in Coconut source)
if TYPE_CHECKING:  #996 (line in Coconut source)
    class _coconut_data_fields_ZipConduit(_coconut.typing.Tuple['ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]):  #996 (line in Coconut source)
        __match_args__ = ('getZipConduit',)  #996 (line in Coconut source)
        def __new__(cls, getZipConduit: 'ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]'):  #996 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #996 (line in Coconut source)
        @_coconut.property  #996 (line in Coconut source)
        def getZipConduit(self) -> 'ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]':  #996 (line in Coconut source)
            raise _coconut.NotImplementedError()  #996 (line in Coconut source)
else:  #996 (line in Coconut source)
    class _coconut_data_fields_ZipConduit(_coconut.NamedTuple("ZipConduit", [("getZipConduit", 'ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]')]), _coconut.typing.Generic[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]):  #996 (line in Coconut source)
        __slots__ = ()  #996 (line in Coconut source)
class ZipConduit(_coconut_data_fields_ZipConduit[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30], _coconut.typing.Generic[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]):  #996 (line in Coconut source)
    """
    newtype ZipConduit i o m r = ZipConduit {getZipConduit :: ConduitT i o m r}
    -- an Applicative that gives the same input to all of the conduits, and
    --  yields what all of them do
    """  #1001 (line in Coconut source)
    __slots__ = ()  #996 (line in Coconut source)
    _coconut_is_data = True  #996 (line in Coconut source)
    __match_args__ = ('getZipConduit',)  #996 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #996 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #996 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #996 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #996 (line in Coconut source)
    def __eq__(self, other):  #996 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #996 (line in Coconut source)
    def __hash__(self):  #996 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #996 (line in Coconut source)
    if not TYPE_CHECKING:  #996 (line in Coconut source)
        getZipConduit: ConduitT[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_R_30]  #996 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #996 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #996 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #996 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #996 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #996 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #996 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getZipConduit,) = _coconut.data_field_getters(1)  #996 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #996 (line in Coconut source)

    @staticmethod  #1002 (line in Coconut source)
    def __pure__(x: T.Any) -> ZipConduit[T.Any, T.Any, T.Any]:  #1003 (line in Coconut source)
        return ZipConduit(_Return(x))  #1003 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_R_30], _coconut_typevar_S_8]) -> ZipConduit[_coconut_typevar_I_22, _coconut_typevar_O_21, _coconut_typevar_S_8]:  #1005 (line in Coconut source)
        return ZipConduit(  #1005 (line in Coconut source)
            self.getZipConduit.__fmap__(func))  #1006 (line in Coconut source)


    def __ap__(  #1009 (line in Coconut source)
        self,  #1010 (line in Coconut source)
        other: ZipConduit[T.Any, T.Any, T.Any]  #1011 (line in Coconut source)
        ) -> ZipConduit[T.Any, T.Any, T.Any]:  #1012 (line in Coconut source)
        return ZipConduit(zipConduitApp(self.getZipConduit, other.getZipConduit))  #1013 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getZipConduit',))  #1013 (line in Coconut source)

def sequenceSources(sources: T.Any) -> Source[T.Any]:  #1016 (line in Coconut source)
    """
    sequenceSources :: (Traversable f, Monad m) => f (ConduitT () o m ()) -> ConduitT () (f o) m ()
    -- lists (or dicts, etc.) of what each source yields, until one of them ends
    """  #1020 (line in Coconut source)
    return ((asTypeOf)(traverse(ZipSource, sources), ZipSource(_done))).getZipSource  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceSources)  #1016 (line in Coconut source)


def sequenceSinks(sinks: T.Any) -> Sink[T.Any, T.Any]:  #1024 (line in Coconut source)
    """
    sequenceSinks :: (Traversable f, Monad m) => f (ConduitT i Void m r) -> ConduitT i Void m (f r)
    -- gives the same input to all of the sinks: sequenceSinks([sumC, lengthC])
    """  #1028 (line in Coconut source)
    return ((asTypeOf)(traverse(ZipSink, sinks), ZipSink(_done))).getZipSink  #1029 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceSinks)  #1024 (line in Coconut source)


def sequenceConduits(conduits: T.Any) -> ConduitT[T.Any, T.Any, T.Any]:  #1032 (line in Coconut source)
    """
    sequenceConduits :: (Traversable f, Monad m) => f (ConduitT i o m r) -> ConduitT i o m (f r)
    -- gives the same input to all of the conduits, and yields what all of
    --  them do
    """  #1037 (line in Coconut source)
    return ((asTypeOf)(traverse(ZipConduit, conduits), ZipConduit(_done))).getZipConduit  #1038 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceConduits)  #1032 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1041 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #1041 (line in Coconut source)

@_coconut_tco  #1046 (line in Coconut source)
def mergeSource(source: Source[_coconut_typevar_A_13]) -> Conduit[_coconut_typevar_B_12, (_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_B_12])]:  #1041 (line in Coconut source)
    """
    mergeSource :: Monad m => ConduitT () i m () -> ConduitT a (i, a) m ()
    -- pairs each input with something from source, until either ends:
    --  mergeSource(yieldMany(count())) numbers them
    """  #1046 (line in Coconut source)
    return _coconut_tail_call_of(_await_with)(_coconut_lambda_partial(_maybe_do, lambda x: (bind)(_next_output(source), (lambda output: (  #1047 (line in Coconut source)
        _Leftover(x) if (isinstance)(output, Left)  #1048 (line in Coconut source)
        else _Under(_Yield((output.x[0], x)), _Then(lambda _: mergeSource(output.x[1]))))))))  #1049 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeSource)  #1041 (line in Coconut source)


_coconut_typevar_I_23 = _coconut.typing.TypeVar("_coconut_typevar_I_23", infer_variance=True)  #1053 (line in Coconut source)

@_coconut_tco  #1058 (line in Coconut source)
def passthroughSink(sink: Sink[_coconut_typevar_I_23, T.Any], final: _coconut.typing.Callable[[T.Any], T.Any]) -> Conduit[_coconut_typevar_I_23, _coconut_typevar_I_23]:  #1053 (line in Coconut source)
    """
    passthroughSink :: Monad m => ConduitT i Void m r -> (r -> m ()) -> ConduitT i i m ()
    -- gives everything that passes through to sink as well, and runs final on
    --  its result
    """  #1058 (line in Coconut source)
    return _coconut_tail_call_of(_pass_through)(final, nothing, (), sink)  #1059 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(passthroughSink)  #1053 (line in Coconut source)


def _pass_through(  #1062 (line in Coconut source)
    final: _coconut.typing.Callable[[T.Any], T.Any],  #1063 (line in Coconut source)
    unsent: Maybe[T.Any],  #1064 (line in Coconut source)
    unused: T.Any,  #1065 (line in Coconut source)
    sink: _C  #1066 (line in Coconut source)
    ) -> _C:  #1067 (line in Coconut source)
    # (an input is only yielded once the sink is done with it, so that the
    #  sink gets it even if whatever is downstream never asks for another)
    send = _maybe_do(_Yield, unsent)  #1070 (line in Coconut source)

    if TYPE_CHECKING:  #1072 (line in Coconut source)
        @_coconut_tco  #1072 (line in Coconut source)
        def go_on(stepped: Stepped[T.Any, T.Any, T.Any]) -> _C:  #1072 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #1072 (line in Coconut source)
                if _coconut.isinstance(stepped, Finished) or _coconut.isinstance(stepped, PutBack) or _coconut.isinstance(stepped, Awaited) or _coconut.isinstance(stepped, Yielded):  #1072 (line in Coconut source)
                    pass  #1072 (line in Coconut source)
                else:  #1072 (line in Coconut source)
                    _coconut.match_must_be_total(stepped)  #1072 (line in Coconut source)
            if _coconut.isinstance(stepped, Finished):  #1074 (line in Coconut source)
                result = stepped.result  #1074 (line in Coconut source)
                return (bind)(send,  #1074 (line in Coconut source)
                    (lambda _: (bind)(_Action(final(result)), const(_forward))))  #1075 (line in Coconut source)
            if _coconut.isinstance(stepped, PutBack):  #1077 (line in Coconut source)
                _coconut_case_x_8 = stepped.x  #1077 (line in Coconut source)
                rest = stepped.rest  #1077 (line in Coconut source)
                return _pass_through(final, unsent, (_coconut_case_x_8, unused), rest)  #1077 (line in Coconut source)
            _coconut_case_item_2 = stepped  #1078 (line in Coconut source)
            if _coconut.bool():  #1078 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, Awaited)  #1078 (line in Coconut source)
                _coconut_case_resume_0 = _coconut_case_item_2.resume  #1078 (line in Coconut source)
                if unused:  #1078 (line in Coconut source)
                    return _pass_through(  #1078 (line in Coconut source)
                        final, unsent, unused[1], _coconut_case_resume_0(Just(unused[0])))  #1079 (line in Coconut source)
            if _coconut.isinstance(stepped, Awaited):  #1081 (line in Coconut source)
                _coconut_case_resume_1 = stepped.resume  #1081 (line in Coconut source)
                return (bind)(send,  #1081 (line in Coconut source)
                    (lambda _: _await_with(lambda x: _pass_through(final, x, (), _coconut_case_resume_1(x)))))  #1082 (line in Coconut source)
            if _coconut.isinstance(stepped, Yielded):  #1084 (line in Coconut source)
                raise TypeError("passthroughSink: the sink yields")  #1085 (line in Coconut source)

            raise _coconut.NotImplementedError  #1072 (line in Coconut source)
    else:  #1072 (line in Coconut source)
        @_coconut_tco  #1072 (line in Coconut source)
        @_coconut_match_params('1 stepped', {"stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": '_C'}, closure={"Stepped": lambda: Stepped, "T": lambda: T, "_C": lambda: _C})  #1072 (line in Coconut source)
        def go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1072 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #1072 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1072 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1072 (line in Coconut source)
            if not _coconut_match_check_11:  #1074 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1074 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[0]  #1074 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_66, Finished):  #1074 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is Finished and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, Finished, 'Finished', 1)  #1074 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #1074 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_67[0]  #1074 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1074 (line in Coconut source)
                                _coconut_match_check_11 = True  #1074 (line in Coconut source)
                if _coconut_match_check_11:  #1074 (line in Coconut source)
                    result = _coconut_match_set_name_result  #1074 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(send,  #1074 (line in Coconut source)
                        (lambda _: (bind)(_Action(final(result)), const(_forward))))  #1075 (line in Coconut source)

            if not _coconut_match_check_11:  #1077 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1077 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #1077 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, PutBack):  #1077 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is PutBack and _coconut.len(_coconut_match_temp_68) == 2 else _coconut_match_data_fields(_coconut_match_temp_68, PutBack, 'PutBack', 2)  #1077 (line in Coconut source)
                        if _coconut_match_temp_69 is not None:  #1077 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_69[0]  #1077 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_69[1]  #1077 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1077 (line in Coconut source)
                                _coconut_match_check_11 = True  #1077 (line in Coconut source)
                if _coconut_match_check_11:  #1077 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1077 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #1077 (line in Coconut source)

                    return _coconut_tail_call_of(_pass_through)(final, unsent, (x, unused), rest)  #1077 (line in Coconut source)

            if not _coconut_match_check_11:  #1078 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1078 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[0]  #1078 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_70, Awaited):  #1078 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is Awaited and _coconut.len(_coconut_match_temp_70) == 1 else _coconut_match_data_fields(_coconut_match_temp_70, Awaited, 'Awaited', 1)  #1078 (line in Coconut source)
                        if _coconut_match_temp_71 is not None:  #1078 (line in Coconut source)
                            _coconut_match_set_name_resume = _coconut_match_temp_71[0]  #1078 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1078 (line in Coconut source)
                                _coconut_match_check_11 = True  #1078 (line in Coconut source)
                if _coconut_match_check_11:  #1078 (line in Coconut source)
                    resume = _coconut_match_set_name_resume  #1078 (line in Coconut source)
                    if unused:  #1078 (line in Coconut source)

                        return _coconut_tail_call_of(_pass_through)(  #1078 (line in Coconut source)
                            final, unsent, unused[1], resume(Just(unused[0])))  #1079 (line in Coconut source)
                    else:  #1078 (line in Coconut source)
                        _coconut_match_check_11 = False  #1078 (line in Coconut source)

            if not _coconut_match_check_11:  #1081 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1081 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[0]  #1081 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_72, Awaited):  #1081 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_temp_72 if _coconut_type(_coconut_match_temp_72) is Awaited and _coconut.len(_coconut_match_temp_72) == 1 else _coconut_match_data_fields(_coconut_match_temp_72, Awaited, 'Awaited', 1)  #1081 (line in Coconut source)
                        if _coconut_match_temp_73 is not None:  #1081 (line in Coconut source)
                            _coconut_match_set_name_resume = _coconut_match_temp_73[0]  #1081 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1081 (line in Coconut source)
                                _coconut_match_check_11 = True  #1081 (line in Coconut source)
                if _coconut_match_check_11:  #1081 (line in Coconut source)
                    resume = _coconut_match_set_name_resume  #1081 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(send,  #1081 (line in Coconut source)
                        (lambda _: _await_with(lambda x: _pass_through(final, x, (), resume(x)))))  #1082 (line in Coconut source)

            if not _coconut_match_check_11:  #1084 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1084 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[0]  #1084 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_74, Yielded):  #1084 (line in Coconut source)
                        _coconut_match_temp_75 = _coconut_match_temp_74 if _coconut_type(_coconut_match_temp_74) is Yielded and _coconut.len(_coconut_match_temp_74) == 2 else _coconut_match_data_fields(_coconut_match_temp_74, Yielded, 'Yielded', 2)  #1084 (line in Coconut source)
                        if _coconut_match_temp_75 is not None:  #1084 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1084 (line in Coconut source)
                                _coconut_match_check_11 = True  #1084 (line in Coconut source)
                if _coconut_match_check_11:  #1084 (line in Coconut source)

                    raise TypeError("passthroughSink: the sink yields")  #1085 (line in Coconut source)


            if _coconut_match_check_11 is False:  #1072 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on', _coconut_match_args, _coconut_match_kwargs)  #1072 (line in Coconut source)




    return _Under(step(sink), _Then(go_on))  #1087 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pass_through)  #1062 (line in Coconut source)


@_coconut_tco  #1090 (line in Coconut source)
def sourceToList(source: Source[T.Any]) -> T.Any:  #1090 (line in Coconut source)
    """
    sourceToList :: Monad m => ConduitT () a m () -> m [a]
    """  #1093 (line in Coconut source)
    return _coconut_tail_call_of(runConduit(_collect(source, ())).__fmap__)(lambda xs: list(reversed(_cells(xs))))  #1094 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceToList)  #1090 (line in Coconut source)


@_coconut_tco  #1097 (line in Coconut source)
def _collect(source: _C, collected: T.Any) -> _C:  #1097 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_next_output(source), (lambda output: (  #1098 (line in Coconut source)
        _Return(collected)  #1099 (line in Coconut source)
        if (isinstance)(output, Left)  #1100 (line in Coconut source)
        else _collect(output.x[1], (output.x[0], collected)))))  #1101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #1097 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1105 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #1114 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Flush: 'Flush[_coconut.typing.Any]'  #1105 (line in Coconut source)
class _coconut_union_Flush(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_14]):  #1105 (line in Coconut source)
    """
    data Flush a = Chunk a | Flush
    -- for streams where something can ask for everything so far to be sent on
    """  #1109 (line in Coconut source)
    __slots__ = ()  #1105 (line in Coconut source)
    if TYPE_CHECKING:  #1105 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Flush[_coconut.typing.Any]], ...]]'  #1105 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Flush[_coconut.typing.Any]]]'  #1105 (line in Coconut source)
    else:  #1105 (line in Coconut source)
        _coconut_union_variants = ('Chunk', 'Flush_')  #1105 (line in Coconut source)

    if TYPE_CHECKING:  #1114 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Chunk[_coconut_typevar_A_14], Flush_[_coconut_typevar_A_14]], func: _coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_B_13]) -> Flush[_coconut_typevar_B_13]:  # pyright: ignore[reportGeneralTypeIssues]  #1114 (line in Coconut source)

            if _coconut.isinstance(self, Chunk):  #1116 (line in Coconut source)
                x = self.x  #1116 (line in Coconut source)
                return Chunk(func(x))  #1116 (line in Coconut source)
            return Flush_()  #1117 (line in Coconut source)

    else:  #1114 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #1114 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1114 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #1114 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1114 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #1114 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1114 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1114 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #1114 (line in Coconut source)
            if not _coconut_match_check_12:  #1116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1116 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #1116 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[0]  #1116 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #1116 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_76, Chunk):  #1116 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is Chunk and _coconut.len(_coconut_match_temp_76) == 1 else _coconut_match_data_fields(_coconut_match_temp_76, Chunk, 'Chunk', 1)  #1116 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_77  #1116 (line in Coconut source)
                        if _coconut_match_temp_78 is not None:  #1116 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_78[0]  #1116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1116 (line in Coconut source)
                                _coconut_match_check_12 = True  #1116 (line in Coconut source)
                if _coconut_match_check_12:  #1116 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1116 (line in Coconut source)
                    func = _coconut_match_set_name_func  #1116 (line in Coconut source)

                    return Chunk(func(x))  #1116 (line in Coconut source)

            if not _coconut_match_check_12:  #1117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #1117 (line in Coconut source)
                if _coconut_match_args_len == 2:  #1117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1117 (line in Coconut source)
                        _coconut_match_check_12 = True  #1117 (line in Coconut source)
                if _coconut_match_check_12:  #1117 (line in Coconut source)

                    return Flush_()  #1117 (line in Coconut source)


            if _coconut_match_check_12 is False:  #1114 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #1114 (line in Coconut source)




    def __show__(self: _coconut.typing.Union[Chunk[_coconut_typevar_A_14], Flush_[_coconut_typevar_A_14]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #1119 (line in Coconut source)
        return ("Flush"  #1120 (line in Coconut source)
            if (_coconut.isinstance)(self, Flush_)  #1121 (line in Coconut source)
            else f"Chunk {showsPrec(11, self[0])('')}")  #1122 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1105 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Flush = _coconut.class_named(_coconut_py_str('Flush'))(_coconut_union_Flush)  #1105 (line in Coconut source)
if TYPE_CHECKING:  #1110 (line in Coconut source)
    class _coconut_data_fields_Chunk(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_14]):  #1110 (line in Coconut source)
        __match_args__ = ('x',)  #1110 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> 'Chunk[_coconut.typing.Any]':  #1110 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1110 (line in Coconut source)
        @_coconut.property  #1110 (line in Coconut source)
        def x(self) -> 'T.Any':  #1110 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1110 (line in Coconut source)
else:  #1110 (line in Coconut source)
    class _coconut_data_fields_Chunk(_coconut.NamedTuple("Chunk", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_14]):  #1110 (line in Coconut source)
        __slots__ = ()  #1110 (line in Coconut source)
class Chunk(_coconut_union_Flush[_coconut_typevar_A_14], _coconut_data_fields_Chunk[_coconut_typevar_A_14], _coconut.union_variant):  #1110 (line in Coconut source)
    __slots__ = ()  #1110 (line in Coconut source)
    _coconut_is_data = True  #1110 (line in Coconut source)
    __match_args__ = ('x',)  #1110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1110 (line in Coconut source)
    def __eq__(self, other):  #1110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1110 (line in Coconut source)
    def __hash__(self):  #1110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1110 (line in Coconut source)
    if not TYPE_CHECKING:  #1110 (line in Coconut source)
        x: T.Any  #1110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1110 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #1110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #1110 (line in Coconut source)
class Flush_(_coconut_union_Flush[_coconut_typevar_A_14], _coconut.collections.namedtuple("Flush_", ()), _coconut.union_variant):  #1111 (line in Coconut source)
    __slots__ = ()  #1111 (line in Coconut source)
    _coconut_is_data = True  #1111 (line in Coconut source)
    __match_args__ = ()  #1111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1111 (line in Coconut source)
    def __eq__(self, other):  #1111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1111 (line in Coconut source)
    def __hash__(self):  #1111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1111 (line in Coconut source)
    if not TYPE_CHECKING:  #1111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1111 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #1111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1111 (line in Coconut source)


if TYPE_CHECKING:  #1105 (line in Coconut source)
    Flush: _coconut.typing.TypeAlias = _coconut.typing.Union[Chunk[_coconut_typevar_A_14], Flush_[_coconut_typevar_A_14]]  #1105 (line in Coconut source)
else:  #1105 (line in Coconut source)
    _coconut_union_Flush.__union_variants__ = (Chunk, Flush_)  #1105 (line in Coconut source)
    _coconut_union_Flush.__union__ = _coconut_union_Flush  #1105 (line in Coconut source)
    Flush = _coconut_union_Flush  #1105 (line in Coconut source)

__all__ = [  #1126 (line in Coconut source)
    "ConduitM",  #1127 (line in Coconut source)
    "Source",  #1128 (line in Coconut source)
    "Conduit",  #1129 (line in Coconut source)
    "Sink",  #1130 (line in Coconut source)
    "Producer",  #1131 (line in Coconut source)
    "Consumer",  #1132 (line in Coconut source)
    "lift",  #1133 (line in Coconut source)
    "liftIO",  #1134 (line in Coconut source)
    "Finished",  #1135 (line in Coconut source)
    "Awaited",  #1136 (line in Coconut source)
    "Yielded",  #1137 (line in Coconut source)
    "PutBack",  #1138 (line in Coconut source)
    "Chunk",  #1139 (line in Coconut source)
    "Flush_",  #1140 (line in Coconut source)
    "await_",  #1141 (line in Coconut source)
    "leftover",  #1142 (line in Coconut source)
    "ConduitT",  #1143 (line in Coconut source)
    "Stepped",  #1144 (line in Coconut source)
    "asConduit",  #1145 (line in Coconut source)
    "runConduit",  #1146 (line in Coconut source)
    "runConduitPure",  #1147 (line in Coconut source)
    "runConduitRes",  #1148 (line in Coconut source)
    "step",  #1149 (line in Coconut source)
    "through",  #1150 (line in Coconut source)
    "proceed",  #1151 (line in Coconut source)
    "yield_",  #1152 (line in Coconut source)
    "yieldM",  #1153 (line in Coconut source)
    "awaitForever",  #1154 (line in Coconut source)
    "toProducer",  #1155 (line in Coconut source)
    "toConsumer",  #1156 (line in Coconut source)
    "bracketP",  #1157 (line in Coconut source)
    "fuse",  #1158 (line in Coconut source)
    "connect",  #1159 (line in Coconut source)
    "fuseBothMaybe",  #1160 (line in Coconut source)
    "fuseBoth",  #1161 (line in Coconut source)
    "fuseUpstream",  #1162 (line in Coconut source)
    "fuseReturnLeftovers",  #1163 (line in Coconut source)
    "fuseLeftovers",  #1164 (line in Coconut source)
    "SealedConduitT",  #1165 (line in Coconut source)
    "sealConduitT",  #1166 (line in Coconut source)
    "unsealConduitT",  #1167 (line in Coconut source)
    "connectResumeConduit",  #1168 (line in Coconut source)
    "connectResume",  #1169 (line in Coconut source)
    "unconsM",  #1170 (line in Coconut source)
    "unconsEitherM",  #1171 (line in Coconut source)
    "transPipe",  #1172 (line in Coconut source)
    "mapOutput",  #1173 (line in Coconut source)
    "mapOutputMaybe",  #1174 (line in Coconut source)
    "mapInput",  #1175 (line in Coconut source)
    "mapInputM",  #1176 (line in Coconut source)
    "catchC",  #1177 (line in Coconut source)
    "handleC",  #1178 (line in Coconut source)
    "tryC",  #1179 (line in Coconut source)
    "zipSources",  #1180 (line in Coconut source)
    "zipSourcesApp",  #1181 (line in Coconut source)
    "zipConduitApp",  #1182 (line in Coconut source)
    "zipSinks",  #1183 (line in Coconut source)
    "ZipSource",  #1184 (line in Coconut source)
    "ZipSink",  #1185 (line in Coconut source)
    "ZipConduit",  #1186 (line in Coconut source)
    "sequenceSources",  #1187 (line in Coconut source)
    "sequenceSinks",  #1188 (line in Coconut source)
    "sequenceConduits",  #1189 (line in Coconut source)
    "mergeSource",  #1190 (line in Coconut source)
    "passthroughSink",  #1191 (line in Coconut source)
    "sourceToList",  #1192 (line in Coconut source)
    "Flush", "_coconut_op_U2e_U7c", "_coconut_op_U3d_U24_U3d", "_coconut_op_U24_U3d", "_coconut_op_U3d_U24", "_coconut_op_U24_U24", "_coconut_op_U24_U24_U2b", "_coconut_op_U24_U24_U2b_U2b", "_coconut_op_U3d_U24_U24_U2b_U2b", "_coconut_op_U24_U24_U2b_U2d", "_coconut_op_U24_U3d_U2b", "_coconut_op_U3d_U24_U24_U2b", "_coconut_op_U3d_U24_U24_U2b_U2d"]  #1193 (line in Coconut source)
