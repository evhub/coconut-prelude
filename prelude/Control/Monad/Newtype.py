#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbf34dfb4

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Monad/Newtype.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Newtype: monads of your own that are wrappers around other
ones, which in Haskell is a newtype with a deriving clause
(GeneralizedNewtypeDeriving):

    # newtype App a = App {unApp :: ReaderT Env IO a}
    #     deriving (Functor, Applicative, Monad, MonadIO, MonadReader Env, ...)

    data App[A](unApp: ReaderT[Env, IO, A]) from MonadNewtype[A]

    @do
    async def greet(name: str) -> App[Unit]:
        env = await ask
        return liftIO(putStrLn(env.greeting + ", " + name))

    runReaderT(greet("Ada").unApp, env)

An App does whatever the monad inside of it does: here, ask, local, liftIO,
catch, bracket, withRunInIO, and so on. The type of its field has to say what
monad that is, for turning things like pure(x) into an App.

App.over(m) makes an App from an action of the monad inside, and App.resolve(m)
one from a placeholder, as a function that runs Apps should do with its
argument: runReaderT(App.resolve(m).unApp, env). (A do block does that for
itself if its return type says that it's an App, as greet's does.)

TransNewtype is for monad transformers of your own that are made from other
ones, where ask, get, and so on are the inner monad's instead:

    data Supply[M, A](unSupply: StateT[int, M, A]) from TransNewtype[A]

    fresh = Supply(StateT(n => pure((n, n + 1))))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #35 (line in Coconut source)
    import typing as T  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    try:  #35 (line in Coconut source)
        T = _coconut.typing  #35 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #35 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #35 (line in Coconut source)

from prelude.base.classes import alt  #37 (line in Coconut source)
from prelude.base.classes import asActionOf  #37 (line in Coconut source)
from prelude.base.classes import bind  #37 (line in Coconut source)
from prelude.base.classes import empty  #37 (line in Coconut source)
from prelude.base.classes import fail  #37 (line in Coconut source)
from prelude.base.classes import fmap  #37 (line in Coconut source)
from prelude.base.classes import lift  #37 (line in Coconut source)
from prelude.base.classes import liftIO  #37 (line in Coconut source)
from prelude.base.classes import Monadic  #37 (line in Coconut source)
from prelude.base.classes import Polymorphic  #37 (line in Coconut source)
from prelude.base.classes import pure  #37 (line in Coconut source)
from prelude.base.instances import defines  #40 (line in Coconut source)
from prelude.base.instances import method  #40 (line in Coconut source)
from prelude.base.types import Just  #41 (line in Coconut source)
from prelude.base.types import Maybe  #41 (line in Coconut source)
from prelude.util import field_types  #42 (line in Coconut source)


@memoize(None)  #45 (line in Coconut source)
@_coconut_tco  #46 (line in Coconut source)
def _null_inside(cls: type) -> T.Any:  #46 (line in Coconut source)
    """An action of the monad that's inside of a newtype, or None if its field's type doesn't say what that is."""  #47 (line in Coconut source)
    inside, = field_types(cls).values()  #48 (line in Coconut source)
    monad = (inside if (__coconut_none_coalesce_0__ := T.get_origin(inside)) is None else __coconut_none_coalesce_0__)  #49 (line in Coconut source)
    if monad is list:  #50 (line in Coconut source)
        return []  #51 (line in Coconut source)
    if (isinstance)(monad, type) and (defines)(monad, "__pure__"):  #52 (line in Coconut source)
        return _coconut_tail_call_of(method(monad, "__pure__"))(None)  #53 (line in Coconut source)
    return None  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_null_inside)  #45 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #57 (line in Coconut source)
class MonadNewtype(Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #57 (line in Coconut source)
    """
    The base class of data types with one field, an action of some other
    monad, that are monads in the same way as it is.
    """  #61 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)

    @classmethod  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def over(cls, m: T.Any) -> T.Self:  #65 (line in Coconut source)
        """An action of the monad inside (which can be a placeholder, such as ask) as one of this one."""  #66 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_inside(cls, m))  # type: ignore  #67 (line in Coconut source)


    @classmethod  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def resolve(cls, m: T.Any) -> T.Self:  #70 (line in Coconut source)
        """m itself, or, if it's a placeholder, such as pure(x), the action that it stands for."""  #71 (line in Coconut source)
        return _coconut_tail_call_of((asActionOf))(m, cls.__pure__(None))  #72 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def unwrap(self) -> T.Any:  #74 (line in Coconut source)
        """The action of the monad inside."""  #75 (line in Coconut source)
        return _coconut_tail_call_of(_inside)(type(self), tuple.__getitem__(self, 0))  # type: ignore  #76 (line in Coconut source)


    @classmethod  #78 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> T.Self:  #79 (line in Coconut source)
        return _coconut_tail_call_of(cls.over)(pure(x))  #79 (line in Coconut source)


    @_coconut_tco  # type: ignore  #81 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  # type: ignore  #81 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(fmap(func, self.unwrap()))  # type: ignore  #81 (line in Coconut source)


    @_coconut_tco  # type: ignore  #85 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  # type: ignore  #85 (line in Coconut source)
        return _coconut_tail_call_of(type(self))((bind)(self.unwrap(), (lambda x: ((asActionOf)(func(x), self)).unwrap())))  # type: ignore  #85 (line in Coconut source)


    @classmethod  #89 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def __fail__(cls, msg: str) -> T.Self:  #90 (line in Coconut source)
        return _coconut_tail_call_of(cls.over)(fail(msg))  #90 (line in Coconut source)


    @classmethod  #92 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def __empty__(cls) -> T.Self:  #93 (line in Coconut source)
        return _coconut_tail_call_of(cls.over)(empty)  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __alt__(self, other: T.Any) -> T.Any:  #95 (line in Coconut source)
        return _coconut_tail_call_of(self.over)(  #95 (line in Coconut source)
            (alt)(self.unwrap(), self.resolve(other).unwrap()))  #96 (line in Coconut source)


    @classmethod  #99 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def __lift__(cls, m: T.Any) -> T.Self:  #100 (line in Coconut source)
        return _coconut_tail_call_of(cls.over)(  #100 (line in Coconut source)
            # (ask, get, and the like get here too, on the way to the monad inside)
            m if (isinstance)(m, Polymorphic) else lift(m))  #102 (line in Coconut source)


    @classmethod  #105 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def __liftIO__(cls, io: T.Any) -> T.Self:  #106 (line in Coconut source)
        return _coconut_tail_call_of(cls.over)(liftIO(io))  #106 (line in Coconut source)


    @classmethod  #108 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def __controlT__(cls, func: T.Any) -> T.Self:  #109 (line in Coconut source)
        return _coconut_tail_call_of(cls.over)(  #109 (line in Coconut source)
            func(lambda m: cls.resolve(m).unwrap()))  #110 (line in Coconut source)


    @classmethod  #113 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def __resultT__(cls, state: T.Any) -> Maybe[T.Any]:  #114 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #114 (line in Coconut source)


    @classmethod  #116 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def __withRunInIO__(cls, inner: T.Any) -> T.Self:  #117 (line in Coconut source)
        from prelude.Control.Monad.IO.Unlift import withRunInIO  #118 (line in Coconut source)
        return _coconut_tail_call_of(cls.__controlT__)(lambda run: withRunInIO(lambda run_io: inner(_coconut_base_compose(run, (run_io, 0, False)))))  #119 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #119 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #119 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def _inside(cls: type, m: T.Any) -> T.Any:  #122 (line in Coconut source)
    _coconut_where_null_0 = _null_inside(cls)  #124 (line in Coconut source)


    if _coconut_where_null_0 is None:  #123 (line in Coconut source)
        return m  #123 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _coconut_where_null_0)  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #122 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #127 (line in Coconut source)
class TransNewtype(MonadNewtype[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #127 (line in Coconut source)
    """
    The base class of data types with one field, an action of some other
    monad transformer, that are monad transformers in the same way as it is.
    """  #131 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)

    @classmethod  #134 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def __lift__(cls, m: T.Any) -> T.Self:  #135 (line in Coconut source)
        return _coconut_tail_call_of(cls.over)(lift(m))  #135 (line in Coconut source)


    @classmethod  #137 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def __controlT__(cls, func: T.Any) -> T.Self:  #138 (line in Coconut source)
        return _coconut_tail_call_of(cls.over)(  #138 (line in Coconut source)
            method(_null_inside(cls), "__controlT__")(  #139 (line in Coconut source)
                lambda run: func(lambda m: run(cls.resolve(m).unwrap()))))  #140 (line in Coconut source)


    @classmethod  #144 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    def __resultT__(cls, state: T.Any) -> Maybe[T.Any]:  #145 (line in Coconut source)
        return _coconut_tail_call_of(method(  #145 (line in Coconut source)
            _null_inside(cls), "__resultT__")  #146 (line in Coconut source)
            )(state)  #147 (line in Coconut source)


    @_coconut_tco  #149 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Self:  #149 (line in Coconut source)
        from prelude.Control.Monad.Morph import hoist  #150 (line in Coconut source)
        return _coconut_tail_call_of(self.over)(hoist(nat, self.unwrap()))  #151 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #151 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #151 (line in Coconut source)

__all__ = ["MonadNewtype", "TransNewtype"]  #154 (line in Coconut source)
