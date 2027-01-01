#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf47c438d

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Functor/Rep.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Rep (the adjunctions package): Functors with a fixed set of
positions, which are the same as functions from a position (their Rep).

    @deriving(Representable)
    data V2[A](x: A, y: A)

    index(V2(1, 2), "y") == 2
    tabulate(V2, len) == V2(1, 1)                           # len("x"), len("y")
    mzipWithRep((+), V2(1, 2), V2(10, 20)) == V2(11, 22)
    distribute([V2(1, 2), V2(3, 4)]) == V2([1, 3], [2, 4])

Instances: functions (whose positions are their arguments), Identity and the
other newtypes like it, such as Sum (whose one position is ()), complex
(False for the real part, and True for the imaginary one), Compose and
ReaderT of others (pairs), Product (Either), Cofree (tuples of positions, a
path from the root), IdentityT, Reverse, Backwards, TracedT, and Proxy; data
types with @deriving(Representable), by the names of their fields; and any type
with the methods __indexRep__(self, position) and __tabulate__(self, func).

What a function returns can't be seen from its arguments in tabulate,
pureRep, askRep, and mfixRep, so they take something to be like first: any
value of the functor, or its type if that's enough to know it.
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)
from inspect import getattr_static as _getattr_static  #27 (line in Coconut source)
from types import FunctionType as _FunctionType  #28 (line in Coconut source)

from prelude.base.classes import Monadic  #30 (line in Coconut source)
from prelude.base.classes import asTypeOf  #30 (line in Coconut source)
from prelude.base.classes import fmap  #30 (line in Coconut source)
from prelude.base.classes import mappend  #30 (line in Coconut source)
from prelude.base.classes import mempty  #30 (line in Coconut source)
from prelude.base.deriving import _set_attr  #31 (line in Coconut source)
from prelude.base.deriving import derivable  #31 (line in Coconut source)
from prelude.base.foldable import foldMap  #32 (line in Coconut source)
from prelude.base.foldable import sequenceA  #32 (line in Coconut source)
from prelude.base.foldable import toList  #32 (line in Coconut source)
from prelude.base.instances import defines  #33 (line in Coconut source)
from prelude.base.instances import method  #33 (line in Coconut source)
from prelude.base.instances import noInstance  #33 (line in Coconut source)
from prelude.base.newtype import Newtype  #34 (line in Coconut source)
from prelude.base.newtype import Wrapper  #34 (line in Coconut source)
from prelude.base.types import Left  #35 (line in Coconut source)
from prelude.base.types import Right  #35 (line in Coconut source)
from prelude.Control.Applicative.Backwards import Backwards  #36 (line in Coconut source)
from prelude.Control.Comonad.Cofree import Cofree  #37 (line in Coconut source)
from prelude.Control.Comonad.Traced import TracedT  #38 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import IdentityT  #39 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #40 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #40 (line in Coconut source)
from prelude.Data.Function import fix  #41 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #42 (line in Coconut source)
from prelude.Data.Functor.Product import Pair  #43 (line in Coconut source)
from prelude.Data.Functor.Reverse import Reverse  #44 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #45 (line in Coconut source)
from prelude.Data.Proxy import Proxy  #46 (line in Coconut source)
from prelude.Data.Void import absurd  #47 (line in Coconut source)


class Representable(T.Protocol):  #50 (line in Coconut source)
    """
    class Distributive f => Representable f where
        type Rep f
        tabulate :: (Rep f -> a) -> f a
        index :: f a -> Rep f -> a
    -- overridden by __tabulate__ and __indexRep__
    """  #57 (line in Coconut source)


@derivable(Representable)  #60 (line in Coconut source)
@_coconut_lazy_annotated  #61 (line in Coconut source)
def _(tp: T.Any) -> None:  #61 (line in Coconut source)
    if not (hasattr)(tp, "_fields"):  #62 (line in Coconut source)
        raise TypeError(  #63 (line in Coconut source)
            f"can only derive Representable for a type with one constructor, unlike {tp.__name__}")  #64 (line in Coconut source)
    _set_attr(tp, "__indexRep__", lambda self, position: getattr(self, position))  #66 (line in Coconut source)
    _set_attr(tp, "__tabulate__", staticmethod(lambda func: tp(*map(func, tp._fields))))  #67 (line in Coconut source)



if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def index(xs: T.Any, position: T.Any) -> T.Any:  #70 (line in Coconut source)
        """
    index :: Representable f => f a -> Rep f -> a
    -- what's at a position
    """  #70 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Reverse, 'Reverse', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Backwards, 'Backwards', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, IdentityT, 'IdentityT', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, TracedT, 'TracedT', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Proxy, 'Proxy', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_xs_0 = xs  #76 (line in Coconut source)
        _coconut_case_position_0 = position  #76 (line in Coconut source)
        if (defines)(_coconut_case_xs_0, "__indexRep__"):  #79 (line in Coconut source)
            return method(_coconut_case_xs_0, "__indexRep__")(_coconut_case_position_0)  #80 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Newtype, _coconut.typing.cast(Newtype, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #81 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  #81 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #81 (line in Coconut source)
            return _coconut_case_xs_1.unwrap()  #81 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(complex, _coconut.typing.cast(complex, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #82 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_1):  #82 (line in Coconut source)
            z = _coconut_sentinel  #82 (line in Coconut source)
            return z.imag if position else z.real  #82 (line in Coconut source)
        _coconut_case_item_0 = xs  #83 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((position,)))  #83 (line in Coconut source)
        _coconut_case_item_1 = position  #83 (line in Coconut source)
        if _coconut.bool():  #83 (line in Coconut source)
            xss = _coconut_sentinel  #83 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Compose)  #83 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #83 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #83 (line in Coconut source)
            _coconut_case_i_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
            j = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
            return index(index(xss, _coconut_case_i_0), j)  #83 (line in Coconut source)
        _coconut_case_item_2 = xs  #84 (line in Coconut source)
        _coconut_case_item_3 = position  #84 (line in Coconut source)
        if _coconut.bool():  #84 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_sentinel  #84 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Pair)  #84 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Left)  #84 (line in Coconut source)
            _coconut_case_i_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_3))[0]  #84 (line in Coconut source)
            return index(_coconut_case_xs_2, _coconut_case_i_1)  #84 (line in Coconut source)
        _coconut_case_item_4 = xs  #85 (line in Coconut source)
        _coconut_case_item_5 = position  #85 (line in Coconut source)
        if _coconut.bool():  #85 (line in Coconut source)
            _coconut_case_xs_3 = _coconut_sentinel  #85 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Pair)  #85 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Right)  #85 (line in Coconut source)
            _coconut_case_i_2 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_5))[0]  #85 (line in Coconut source)
            return index(_coconut_case_xs_3, _coconut_case_i_2)  #85 (line in Coconut source)
        if _coconut.isinstance(xs, Reverse):  #86 (line in Coconut source)
            _coconut_case_xs_4 = _coconut_case_position_1 = _coconut_sentinel  #86 (line in Coconut source)
            return index(_coconut_case_xs_4, _coconut_case_position_1)  #86 (line in Coconut source)
        if _coconut.isinstance(xs, Backwards):  #87 (line in Coconut source)
            _coconut_case_xs_5 = _coconut_case_position_2 = _coconut_sentinel  #87 (line in Coconut source)
            return index(_coconut_case_xs_5, _coconut_case_position_2)  #87 (line in Coconut source)
        if _coconut.isinstance(xs, IdentityT):  #88 (line in Coconut source)
            _coconut_case_xs_6 = _coconut_case_position_3 = _coconut_sentinel  #88 (line in Coconut source)
            return index(_coconut_case_xs_6, _coconut_case_position_3)  #88 (line in Coconut source)
        _coconut_case_item_6 = xs  #89 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(ReaderT, _coconut.typing.cast(ReaderT, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #89 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((position,)))  #89 (line in Coconut source)
        _coconut_case_item_7 = position  #89 (line in Coconut source)
        if _coconut.bool():  #89 (line in Coconut source)
            m = _coconut_sentinel  #89 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_6, _coconut_case_instance_2)  #89 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #89 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #89 (line in Coconut source)
            _coconut_case_e_0 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #89 (line in Coconut source)
            _coconut_case_position_4 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #89 (line in Coconut source)
            return index(runReaderT(m, _coconut_case_e_0), _coconut_case_position_4)  #89 (line in Coconut source)
        _coconut_case_item_8 = xs  #90 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((position,)))  #90 (line in Coconut source)
        _coconut_case_item_9 = position  #90 (line in Coconut source)
        if _coconut.bool():  #90 (line in Coconut source)
            _coconut_case_w_0 = _coconut_sentinel  #90 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, TracedT)  #90 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #90 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 2  #90 (line in Coconut source)
            _coconut_case_e_1 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #90 (line in Coconut source)
            _coconut_case_position_5 = _coconut_case_item_9[1]  # pyright: ignore[reportGeneralTypeIssues]  #90 (line in Coconut source)
            return index(_coconut_case_w_0, _coconut_case_position_5)(_coconut_case_e_1)  #90 (line in Coconut source)
        _coconut_case_item_10 = xs  #91 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Cofree, _coconut.typing.cast(Cofree, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #91 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((position,)))  #91 (line in Coconut source)
        _coconut_case_item_11 = position  #91 (line in Coconut source)
        if _coconut.bool():  #91 (line in Coconut source)
            _coconut_case_w_1 = _coconut_sentinel  #91 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_3)  #91 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes))  #91 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 0  #91 (line in Coconut source)
            return _coconut_case_w_1.head  #91 (line in Coconut source)
        _coconut_case_item_12 = xs  #92 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Cofree, _coconut.typing.cast(Cofree, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #92 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((position,)))  #92 (line in Coconut source)
        _coconut_case_item_13 = position  #92 (line in Coconut source)
        if _coconut.bool():  #92 (line in Coconut source)
            _coconut_case_w_2 = _coconut_sentinel  #92 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_12, _coconut_case_instance_4)  #92 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #92 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) >= 1  #92 (line in Coconut source)
            step = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)
            steps = _coconut.list(_coconut_case_item_13)[1:]  #92 (line in Coconut source)
            return index(  #92 (line in Coconut source)
                index(_coconut_case_w_2.tail, step), tuple(steps))  #93 (line in Coconut source)
        if _coconut.isinstance(xs, Proxy):  #95 (line in Coconut source)
            _coconut_case_position_6 = _coconut_sentinel  #95 (line in Coconut source)
            return absurd(_coconut_case_position_6)  #95 (line in Coconut source)
        _coconut_case_xs_7 = _coconut_case_position_7 = _coconut_sentinel  #96 (line in Coconut source)
        if callable(_coconut_case_xs_7):  #96 (line in Coconut source)
            return _coconut_case_xs_7(_coconut_case_position_7)  #96 (line in Coconut source)
        _coconut_case_xs_8 = _coconut_sentinel  #97 (line in Coconut source)
        return noInstance("Representable", _coconut_case_xs_8)  #97 (line in Coconut source)


else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('0 xs, position', {"xs": 'T.Any', "position": 'T.Any', "return": 'T.Any'})  #70 (line in Coconut source)
    def index(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """
    index :: Representable f => f a -> Rep f -> a
    -- what's at a position
    """  #70 (line in Coconut source)
        while True:  #70 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

            _coconut_match_iterators_0 = _coconut_match_iterators()  #70 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #70 (line in Coconut source)
            if not TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #70 (line in Coconut source)
            if not _coconut_match_check_0:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #76 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #76 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1  #76 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_match_temp_2  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_0 = True  #76 (line in Coconut source)
                if _coconut_match_check_0:  #76 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #76 (line in Coconut source)
                    position = _coconut_match_set_name_position  #76 (line in Coconut source)
                    if (defines)(xs, "__indexRep__"):  #79 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #76 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #76 (line in Coconut source)

                        return _coconut_tail_call_of(method(xs, "__indexRep__"))(position)  #80 (line in Coconut source)
                    else:  #79 (line in Coconut source)
                        _coconut_match_check_0 = False  #76 (line in Coconut source)

            if not _coconut_match_check_0:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], Newtype):  #81 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_args[0]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #81 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #81 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #81 (line in Coconut source)

                    return _coconut_tail_call_of(xs.unwrap)()  #81 (line in Coconut source)

            if not _coconut_match_check_0:  #82 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #82 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #82 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_3, complex):  #82 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_3  #82 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_4  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
                if _coconut_match_check_0:  #82 (line in Coconut source)
                    z = _coconut_match_set_name_z  #82 (line in Coconut source)
                    position = _coconut_match_set_name_position  #82 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #82 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #82 (line in Coconut source)

                    return z.imag if position else z.real  #82 (line in Coconut source)

            if not _coconut_match_check_0:  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
                if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #83 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #83 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_5, Compose if TYPE_CHECKING or _coconut_type(Compose) is _coconut_type else _coconut_checkable(Compose))) and ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2):  #83 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_6[0]  #83 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_6[1]  #83 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #83 (line in Coconut source)
                            _coconut_match_set_name_xss = _coconut_match_temp_7[0]  #83 (line in Coconut source)
                            if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                _coconut_match_check_0 = True  #83 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #83 (line in Coconut source)
                            _coconut_match_check_0 = None  #83 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_5, Compose, 'Compose', 1, ())  #83 (line in Coconut source)
                if _coconut_match_check_0:  #83 (line in Coconut source)
                    xss = _coconut_match_set_name_xss  #83 (line in Coconut source)
                    i = _coconut_match_set_name_i  #83 (line in Coconut source)
                    j = _coconut_match_set_name_j  #83 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #83 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #83 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #83 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Compose(xss), (i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)

                    try:  #83 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #83 (line in Coconut source)
                    except _coconut.NameError:  #83 (line in Coconut source)
                        _coconut_tre_check_0 = False  #83 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #83 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (index(xss, i), j,), {}  #83 (line in Coconut source)
                        continue  #83 (line in Coconut source)
                    else:  #83 (line in Coconut source)
                        return _coconut_tail_call_of(index)(index(xss, i), j)  #83 (line in Coconut source)


            if not _coconut_match_check_0:  #84 (line in Coconut source)
                if not TYPE_CHECKING:  #84 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Pair if TYPE_CHECKING or _coconut_type(Pair) is _coconut_type else _coconut_checkable(Pair))) if _coconut_match_args_len == 2 else False  #84 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #84 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #84 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[0]  #84 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[1]  #84 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Pair if TYPE_CHECKING or _coconut_type(Pair) is _coconut_type else _coconut_checkable(Pair)))) and (_coconut.isinstance(_coconut_match_temp_9, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #84 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_8, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Left, 'Left', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                            if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_10 is not None):  #84 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_0[0]  #84 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_match_temp_10[0]  #84 (line in Coconut source)
                                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                    _coconut_match_check_0 = True  #84 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #84 (line in Coconut source)
                                _coconut_match_check_0 = None  #84 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_8, Pair, 'Pair', 2, ())  #84 (line in Coconut source)
                    if _coconut_match_check_0:  #84 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #84 (line in Coconut source)
                        i = _coconut_match_set_name_i  #84 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #84 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #84 (line in Coconut source)

                        try:  #84 (line in Coconut source)
                            _coconut_tre_check_0 = index is _coconut_recursive_func_0  #84 (line in Coconut source)
                        except _coconut.NameError:  #84 (line in Coconut source)
                            _coconut_tre_check_0 = False  #84 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #84 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (xs, i,), {}  #84 (line in Coconut source)
                            continue  #84 (line in Coconut source)
                        else:  #84 (line in Coconut source)
                            return _coconut_tail_call_of(index)(xs, i)  #84 (line in Coconut source)


            if not _coconut_match_check_0:  #85 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #85 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #85 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[0]  #85 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[1]  #85 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, Pair if TYPE_CHECKING or _coconut_type(Pair) is _coconut_type else _coconut_checkable(Pair)))) and (_coconut.isinstance(_coconut_match_temp_12, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #85 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Pair, 'Pair', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_11 else _coconut_match_temp_11  # type: _coconut_matched_fields  #85 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                            if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #85 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_13[1]  #85 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_match_temp_14[0]  #85 (line in Coconut source)
                                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                    _coconut_match_check_0 = True  #85 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #85 (line in Coconut source)
                                _coconut_match_check_0 = None  #85 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_11, Pair, 'Pair', 2, ())  #85 (line in Coconut source)
                    if _coconut_match_check_0:  #85 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #85 (line in Coconut source)
                        i = _coconut_match_set_name_i  #85 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #85 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #85 (line in Coconut source)

                        try:  #85 (line in Coconut source)
                            _coconut_tre_check_0 = index is _coconut_recursive_func_0  #85 (line in Coconut source)
                        except _coconut.NameError:  #85 (line in Coconut source)
                            _coconut_tre_check_0 = False  #85 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #85 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (xs, i,), {}  #85 (line in Coconut source)
                            continue  #85 (line in Coconut source)
                        else:  #85 (line in Coconut source)
                            return _coconut_tail_call_of(index)(xs, i)  #85 (line in Coconut source)


            if not _coconut_match_check_0:  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #86 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #86 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Reverse if TYPE_CHECKING or _coconut_type(Reverse) is _coconut_type else _coconut_checkable(Reverse)):  #86 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, Reverse, 'Reverse', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_16  #86 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #86 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_17[0]  #86 (line in Coconut source)
                            if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                _coconut_match_check_0 = True  #86 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #86 (line in Coconut source)
                            _coconut_match_check_0 = None  #86 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, Reverse, 'Reverse', 1, ())  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #86 (line in Coconut source)
                    position = _coconut_match_set_name_position  #86 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #86 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #86 (line in Coconut source)

                    try:  #86 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #86 (line in Coconut source)
                    except _coconut.NameError:  #86 (line in Coconut source)
                        _coconut_tre_check_0 = False  #86 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #86 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (xs, position,), {}  #86 (line in Coconut source)
                        continue  #86 (line in Coconut source)
                    else:  #86 (line in Coconut source)
                        return _coconut_tail_call_of(index)(xs, position)  #86 (line in Coconut source)


            if not _coconut_match_check_0:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #87 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Backwards if TYPE_CHECKING or _coconut_type(Backwards) is _coconut_type else _coconut_checkable(Backwards)):  #87 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Backwards, 'Backwards', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_19  #87 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #87 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_20[0]  #87 (line in Coconut source)
                            if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                _coconut_match_check_0 = True  #87 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #87 (line in Coconut source)
                            _coconut_match_check_0 = None  #87 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, Backwards, 'Backwards', 1, ())  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #87 (line in Coconut source)
                    position = _coconut_match_set_name_position  #87 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #87 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #87 (line in Coconut source)

                    try:  #87 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #87 (line in Coconut source)
                    except _coconut.NameError:  #87 (line in Coconut source)
                        _coconut_tre_check_0 = False  #87 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #87 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (xs, position,), {}  #87 (line in Coconut source)
                        continue  #87 (line in Coconut source)
                    else:  #87 (line in Coconut source)
                        return _coconut_tail_call_of(index)(xs, position)  #87 (line in Coconut source)


            if not _coconut_match_check_0:  #88 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #88 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #88 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, IdentityT if TYPE_CHECKING or _coconut_type(IdentityT) is _coconut_type else _coconut_checkable(IdentityT)):  #88 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, IdentityT, 'IdentityT', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_22  #88 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #88 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_23[0]  #88 (line in Coconut source)
                            if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #88 (line in Coconut source)
                            _coconut_match_check_0 = None  #88 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_21, IdentityT, 'IdentityT', 1, ())  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #88 (line in Coconut source)
                    position = _coconut_match_set_name_position  #88 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #88 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #88 (line in Coconut source)

                    try:  #88 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #88 (line in Coconut source)
                    except _coconut.NameError:  #88 (line in Coconut source)
                        _coconut_tre_check_0 = False  #88 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #88 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (xs, position,), {}  #88 (line in Coconut source)
                        continue  #88 (line in Coconut source)
                    else:  #88 (line in Coconut source)
                        return _coconut_tail_call_of(index)(xs, position)  #88 (line in Coconut source)


            if not _coconut_match_check_0:  #89 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #89 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], ReaderT):  #89 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_args[0]  #89 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[1]  #89 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 2):  #89 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_24[0]  #89 (line in Coconut source)
                            _coconut_match_set_name_position = _coconut_match_temp_24[1]  #89 (line in Coconut source)
                            if not _coconut_match_kwargs:  #89 (line in Coconut source)
                                _coconut_match_check_0 = True  #89 (line in Coconut source)
                if _coconut_match_check_0:  #89 (line in Coconut source)
                    m = _coconut_match_set_name_m  #89 (line in Coconut source)
                    e = _coconut_match_set_name_e  #89 (line in Coconut source)
                    position = _coconut_match_set_name_position  #89 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #89 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #89 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #89 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(m `isinstance` ReaderT, (e, position))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #89 (line in Coconut source)

                    try:  #89 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #89 (line in Coconut source)
                    except _coconut.NameError:  #89 (line in Coconut source)
                        _coconut_tre_check_0 = False  #89 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #89 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (runReaderT(m, e), position,), {}  #89 (line in Coconut source)
                        continue  #89 (line in Coconut source)
                    else:  #89 (line in Coconut source)
                        return _coconut_tail_call_of(index)(runReaderT(m, e), position)  #89 (line in Coconut source)


            if not _coconut_match_check_0:  #90 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
                if _coconut_match_args_len == 2:  #90 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #90 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #90 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_25, TracedT if TYPE_CHECKING or _coconut_type(TracedT) is _coconut_type else _coconut_checkable(TracedT))) and ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) == 2):  #90 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, TracedT, 'TracedT', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_26[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_26[1]  #90 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #90 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_27[0]  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_0 = True  #90 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #90 (line in Coconut source)
                            _coconut_match_check_0 = None  #90 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_25, TracedT, 'TracedT', 1, ())  #90 (line in Coconut source)
                if _coconut_match_check_0:  #90 (line in Coconut source)
                    w = _coconut_match_set_name_w  #90 (line in Coconut source)
                    e = _coconut_match_set_name_e  #90 (line in Coconut source)
                    position = _coconut_match_set_name_position  #90 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #90 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #90 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #90 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TracedT(w), (e, position))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)

                    return _coconut_tail_call_of(index(w, position))(e)  #90 (line in Coconut source)

            if not _coconut_match_check_0:  #91 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("w" not in _coconut_match_kwargs):  #91 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], Cofree):  #91 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_args[0]  #91 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[1]  #91 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 0):  #91 (line in Coconut source)
                            if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                _coconut_match_check_0 = True  #91 (line in Coconut source)
                if _coconut_match_check_0:  #91 (line in Coconut source)
                    w = _coconut_match_set_name_w  #91 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #91 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #91 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #91 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(w `isinstance` Cofree, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)

                    return w.head  #91 (line in Coconut source)

            if not _coconut_match_check_0:  #92 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("w" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                    if ((isinstance)(_coconut_match_args[0], Cofree)) and ((not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0))):  #92 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_args[0]  #92 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #92 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_29) >= 1:  #92 (line in Coconut source)
                            _coconut_match_set_name_step = _coconut_match_temp_29[0]  #92 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29[1:]  #92 (line in Coconut source)
                            _coconut_match_set_name_steps = _coconut_match_temp_30  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_0 = True  #92 (line in Coconut source)
                if _coconut_match_check_0:  #92 (line in Coconut source)
                    w = _coconut_match_set_name_w  #92 (line in Coconut source)
                    step = _coconut_match_set_name_step  #92 (line in Coconut source)
                    steps = _coconut_match_set_name_steps  #92 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #92 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #92 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #92 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(w `isinstance` Cofree, (step, *steps))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #92 (line in Coconut source)

                    try:  #92 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #92 (line in Coconut source)
                    except _coconut.NameError:  #92 (line in Coconut source)
                        _coconut_tre_check_0 = False  #92 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #92 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #92 (line in Coconut source)
                            index(w.tail, step), tuple(steps),), {}  #93 (line in Coconut source)
                        continue  #92 (line in Coconut source)
                    else:  #92 (line in Coconut source)
                        return _coconut_tail_call_of(index)(  #92 (line in Coconut source)
                            index(w.tail, step), tuple(steps))  #93 (line in Coconut source)


            if not _coconut_match_check_0:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #95 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #95 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Proxy if TYPE_CHECKING or _coconut_type(Proxy) is _coconut_type else _coconut_checkable(Proxy)):  #95 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, Proxy, 'Proxy', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_32  #95 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_0 = True  #95 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #95 (line in Coconut source)
                            _coconut_match_check_0 = None  #95 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_31, Proxy, 'Proxy', 1, ())  #95 (line in Coconut source)
                if _coconut_match_check_0:  #95 (line in Coconut source)
                    position = _coconut_match_set_name_position  #95 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #95 (line in Coconut source)
                        position, = _coconut_match_iterators_0.finish((0,), position)  #95 (line in Coconut source)

                    return _coconut_tail_call_of(absurd)(position)  #95 (line in Coconut source)

            if not _coconut_match_check_0:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #96 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #96 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_34  #96 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_match_temp_35  #96 (line in Coconut source)
                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                        _coconut_match_check_0 = True  #96 (line in Coconut source)
                if _coconut_match_check_0:  #96 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #96 (line in Coconut source)
                    position = _coconut_match_set_name_position  #96 (line in Coconut source)
                    if callable(xs):  #96 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #96 (line in Coconut source)
                            position, = _coconut_match_iterators_0.finish((0,), position)  #96 (line in Coconut source)

                        return _coconut_tail_call_of(xs)(position)  #96 (line in Coconut source)
                    else:  #96 (line in Coconut source)
                        _coconut_match_check_0 = False  #96 (line in Coconut source)

            if not _coconut_match_check_0:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #97 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_args[0]  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #97 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #97 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #97 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Representable", xs)  #97 (line in Coconut source)



            if not _coconut_match_check_0:  #70 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def index', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #70 (line in Coconut source)
            return None  #70 (line in Coconut source)

    _coconut_recursive_func_0 = index  #70 (line in Coconut source)



if TYPE_CHECKING:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def tabulate(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #100 (line in Coconut source)
        """
    tabulate :: Representable f => (Rep f -> a) -> f a
    -- func at each position, in the same functor as like (or like itself, if it's a type)
    """  #100 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Reverse, 'Reverse', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Backwards, 'Backwards', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, IdentityT, 'IdentityT', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, TracedT, 'TracedT', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        _coconut_case_like_0 = like  #106 (line in Coconut source)
        if (defines)(_coconut_case_like_0, "__tabulate__") and not _is_unbound(_coconut_case_like_0):  #106 (line in Coconut source)
            return method(_coconut_case_like_0, "__tabulate__")(func)  #107 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #108 (line in Coconut source)
        if _coconut.is_instance(like, _coconut_case_instance_5):  #108 (line in Coconut source)
            _coconut_case_like_1 = _coconut_sentinel  #108 (line in Coconut source)
            return _tabulate_type(_coconut_case_like_1, func)  #108 (line in Coconut source)
        _coconut_case_item_14 = like  #109 (line in Coconut source)
        if _coconut.bool():  #112 (line in Coconut source)
            _coconut_case_like_2 = _coconut_sentinel  #109 (line in Coconut source)
            return _tabulate_type(type(_coconut_case_like_2), func)  #112 (line in Coconut source)
        if _coconut.isinstance(like, Compose):  #113 (line in Coconut source)
            xss = _coconut_sentinel  #113 (line in Coconut source)
            return Compose(tabulate(xss, lambda i: tabulate(index(xss, i), lambda j: func((i, j)))))  #114 (line in Coconut source)
        if _coconut.isinstance(like, Pair):  #115 (line in Coconut source)
            _coconut_case_xs_9 = ys = _coconut_sentinel  #115 (line in Coconut source)
            return Pair(  #115 (line in Coconut source)
                tabulate(_coconut_case_xs_9, _coconut_base_compose(Left, (func, 0, False))), tabulate(ys, _coconut_base_compose(Right, (func, 0, False))))  #116 (line in Coconut source)
        if _coconut.isinstance(like, Reverse):  #118 (line in Coconut source)
            _coconut_case_xs_10 = _coconut_sentinel  #118 (line in Coconut source)
            return Reverse(tabulate(_coconut_case_xs_10, func))  #118 (line in Coconut source)
        if _coconut.isinstance(like, Backwards):  #119 (line in Coconut source)
            _coconut_case_xs_11 = _coconut_sentinel  #119 (line in Coconut source)
            return Backwards(tabulate(_coconut_case_xs_11, func))  #119 (line in Coconut source)
        if _coconut.isinstance(like, IdentityT):  #120 (line in Coconut source)
            _coconut_case_xs_12 = _coconut_sentinel  #120 (line in Coconut source)
            return IdentityT(tabulate(_coconut_case_xs_12, func))  #120 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(ReaderT, _coconut.typing.cast(ReaderT, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        if _coconut.is_instance(like, _coconut_case_instance_6):  #121 (line in Coconut source)
            _coconut_case_like_3 = _coconut_sentinel  #121 (line in Coconut source)
            return ReaderT(lambda e: tabulate(runReaderT(_coconut_case_like_3, e), lambda position: func((e, position))))  #122 (line in Coconut source)
        if _coconut.isinstance(like, TracedT):  #123 (line in Coconut source)
            w = _coconut_sentinel  #123 (line in Coconut source)
            return TracedT(tabulate(w, lambda position: lambda e: func((e, position))))  #123 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Cofree, _coconut.typing.cast(Cofree, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
        if _coconut.is_instance(like, _coconut_case_instance_7):  #124 (line in Coconut source)
            _coconut_case_like_4 = _coconut_sentinel  #124 (line in Coconut source)
            return Cofree.lazy(  #125 (line in Coconut source)
                func(()),  #126 (line in Coconut source)
                lambda: tabulate(  #127 (line in Coconut source)
                    _coconut_case_like_4.tail, lambda step: tabulate(_coconut_case_like_4, lambda steps: func((step, *steps)))))  #128 (line in Coconut source)
        _coconut_case_like_5 = _coconut_sentinel  #131 (line in Coconut source)
        if callable(_coconut_case_like_5):  #131 (line in Coconut source)
            return func  #131 (line in Coconut source)
        _coconut_case_like_6 = _coconut_sentinel  #132 (line in Coconut source)
        return noInstance("Representable", _coconut_case_like_6)  #132 (line in Coconut source)


else:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    @_coconut_match_params('0 like, func', {"like": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #100 (line in Coconut source)
    def tabulate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
        """
    tabulate :: Representable f => (Rep f -> a) -> f a
    -- func at each position, in the same functor as like (or like itself, if it's a type)
    """  #100 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #100 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #100 (line in Coconut source)
        if not _coconut_match_check_1:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #106 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #106 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_36  #106 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_37  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                like = _coconut_match_set_name_like  #106 (line in Coconut source)
                func = _coconut_match_set_name_func  #106 (line in Coconut source)
                if (defines)(like, "__tabulate__") and not _is_unbound(like):  #106 (line in Coconut source)

                    return _coconut_tail_call_of(method(like, "__tabulate__"))(func)  #107 (line in Coconut source)
                else:  #106 (line in Coconut source)
                    _coconut_match_check_1 = False  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #108 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #108 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_38, type):  #108 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_38  #108 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_39  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_1 = True  #108 (line in Coconut source)
            if _coconut_match_check_1:  #108 (line in Coconut source)
                like = _coconut_match_set_name_like  #108 (line in Coconut source)
                func = _coconut_match_set_name_func  #108 (line in Coconut source)

                return _coconut_tail_call_of(_tabulate_type)(like, func)  #108 (line in Coconut source)

        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #109 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #109 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_40, (Newtype, complex, Proxy)):  #109 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_40  #109 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_41  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                like = _coconut_match_set_name_like  #109 (line in Coconut source)
                func = _coconut_match_set_name_func  #109 (line in Coconut source)

                return _coconut_tail_call_of(_tabulate_type)(type(like), func)  #112 (line in Coconut source)

        if not _coconut_match_check_1:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #113 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Compose if TYPE_CHECKING or _coconut_type(Compose) is _coconut_type else _coconut_checkable(Compose)):  #113 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_43  #113 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_xss = _coconut_match_temp_44[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_1 = True  #113 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #113 (line in Coconut source)
                        _coconut_match_check_1 = None  #113 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_42, Compose, 'Compose', 1, ())  #113 (line in Coconut source)
            if _coconut_match_check_1:  #113 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #113 (line in Coconut source)
                func = _coconut_match_set_name_func  #113 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(tabulate(xss, lambda i: tabulate(index(xss, i), lambda j: func((i, j)))))  #114 (line in Coconut source)

        if not _coconut_match_check_1:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Pair if TYPE_CHECKING or _coconut_type(Pair) is _coconut_type else _coconut_checkable(Pair)):  #115 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_46  #115 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_47[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_47[1]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_1 = True  #115 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #115 (line in Coconut source)
                        _coconut_match_check_1 = None  #115 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_45, Pair, 'Pair', 2, ())  #115 (line in Coconut source)
            if _coconut_match_check_1:  #115 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #115 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #115 (line in Coconut source)
                func = _coconut_match_set_name_func  #115 (line in Coconut source)

                return _coconut_tail_call_of(Pair)(  #115 (line in Coconut source)
                    tabulate(xs, _coconut_base_compose(Left, (func, 0, False))), tabulate(ys, _coconut_base_compose(Right, (func, 0, False))))  #116 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Reverse if TYPE_CHECKING or _coconut_type(Reverse) is _coconut_type else _coconut_checkable(Reverse)):  #118 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_48, Reverse, 'Reverse', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_49  #118 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #118 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_50[0]  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_1 = True  #118 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #118 (line in Coconut source)
                        _coconut_match_check_1 = None  #118 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_48, Reverse, 'Reverse', 1, ())  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #118 (line in Coconut source)
                func = _coconut_match_set_name_func  #118 (line in Coconut source)

                return _coconut_tail_call_of(Reverse)(tabulate(xs, func))  #118 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Backwards if TYPE_CHECKING or _coconut_type(Backwards) is _coconut_type else _coconut_checkable(Backwards)):  #119 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_51, Backwards, 'Backwards', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_52  #119 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_53[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_1 = True  #119 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #119 (line in Coconut source)
                        _coconut_match_check_1 = None  #119 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_51, Backwards, 'Backwards', 1, ())  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #119 (line in Coconut source)
                func = _coconut_match_set_name_func  #119 (line in Coconut source)

                return _coconut_tail_call_of(Backwards)(tabulate(xs, func))  #119 (line in Coconut source)

        if not _coconut_match_check_1:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, IdentityT if TYPE_CHECKING or _coconut_type(IdentityT) is _coconut_type else _coconut_checkable(IdentityT)):  #120 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_54, IdentityT, 'IdentityT', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_55  #120 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_56[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_1 = True  #120 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_56 is None:  #120 (line in Coconut source)
                        _coconut_match_check_1 = None  #120 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_54, IdentityT, 'IdentityT', 1, ())  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #120 (line in Coconut source)
                func = _coconut_match_set_name_func  #120 (line in Coconut source)

                return _coconut_tail_call_of(IdentityT)(tabulate(xs, func))  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #121 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #121 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_57, ReaderT):  #121 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_57  #121 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_58  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_1 = True  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                like = _coconut_match_set_name_like  #121 (line in Coconut source)
                func = _coconut_match_set_name_func  #121 (line in Coconut source)

                return _coconut_tail_call_of(ReaderT)(lambda e: tabulate(runReaderT(like, e), lambda position: func((e, position))))  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, TracedT if TYPE_CHECKING or _coconut_type(TracedT) is _coconut_type else _coconut_checkable(TracedT)):  #123 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_59, TracedT, 'TracedT', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_60  #123 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_61[0]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_1 = True  #123 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #123 (line in Coconut source)
                        _coconut_match_check_1 = None  #123 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_59, TracedT, 'TracedT', 1, ())  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                w = _coconut_match_set_name_w  #123 (line in Coconut source)
                func = _coconut_match_set_name_func  #123 (line in Coconut source)

                return _coconut_tail_call_of(TracedT)(tabulate(w, lambda position: lambda e: func((e, position))))  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #124 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #124 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_62, Cofree):  #124 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_62  #124 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_63  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_1 = True  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                like = _coconut_match_set_name_like  #124 (line in Coconut source)
                func = _coconut_match_set_name_func  #124 (line in Coconut source)

                return _coconut_tail_call_of(Cofree.lazy)(  #125 (line in Coconut source)
                    func(()),  #126 (line in Coconut source)
                    lambda: tabulate(  #127 (line in Coconut source)
                        like.tail, lambda step: tabulate(like, lambda steps: func((step, *steps)))))  #128 (line in Coconut source)

        if not _coconut_match_check_1:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #131 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #131 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_64  #131 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_65  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_1 = True  #131 (line in Coconut source)
            if _coconut_match_check_1:  #131 (line in Coconut source)
                like = _coconut_match_set_name_like  #131 (line in Coconut source)
                func = _coconut_match_set_name_func  #131 (line in Coconut source)
                if callable(like):  #131 (line in Coconut source)

                    return func  #131 (line in Coconut source)
                else:  #131 (line in Coconut source)
                    _coconut_match_check_1 = False  #131 (line in Coconut source)

        if not _coconut_match_check_1:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_1 = True  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                like = _coconut_match_set_name_like  #132 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Representable", like)  #132 (line in Coconut source)



        if not _coconut_match_check_1:  #100 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def tabulate', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #100 (line in Coconut source)




def _is_unbound(like: T.Any) -> bool:  #135 (line in Coconut source)
    """Whether like is a type whose __tabulate__ needs one of its values."""  #136 (line in Coconut source)
    return ((_coconut.isinstance)(  #137 (line in Coconut source)
        like, type) and (isinstance)(  #138 (line in Coconut source)
        _getattr_static(like, "__tabulate__", None), _FunctionType))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_unbound)  #135 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def _tabulate_type(like: type, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #143 (line in Coconut source)

        if (issubclass)(like, Newtype):  #145 (line in Coconut source)
            return T.cast(T.Any, like)(func(()))  #145 (line in Coconut source)
        if (_coconut.issubclass)(like, complex):  #146 (line in Coconut source)
            return complex(func(False), func(True))  #146 (line in Coconut source)
        if (issubclass)(like, Proxy):  #147 (line in Coconut source)
            return Proxy()  #147 (line in Coconut source)
        raise TypeError(  #149 (line in Coconut source)
            f"tabulate needs a value to be like, rather than the type {like.__name__}")  #150 (line in Coconut source)


else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('0 like, func', {"like": 'type', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #143 (line in Coconut source)
    def _tabulate_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #143 (line in Coconut source)
        if not _coconut_match_check_2:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #145 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #145 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_66  #145 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_67  #145 (line in Coconut source)
                if not _coconut_match_kwargs:  #145 (line in Coconut source)
                    _coconut_match_check_2 = True  #145 (line in Coconut source)
            if _coconut_match_check_2:  #145 (line in Coconut source)
                like = _coconut_match_set_name_like  #145 (line in Coconut source)
                func = _coconut_match_set_name_func  #145 (line in Coconut source)
                if (issubclass)(like, Newtype):  #145 (line in Coconut source)

                    return T.cast(T.Any, like)(func(()))  #145 (line in Coconut source)
                else:  #145 (line in Coconut source)
                    _coconut_match_check_2 = False  #145 (line in Coconut source)

        if not _coconut_match_check_2:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #146 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #146 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_68  #146 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_69  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_2 = True  #146 (line in Coconut source)
            if _coconut_match_check_2:  #146 (line in Coconut source)
                like = _coconut_match_set_name_like  #146 (line in Coconut source)
                func = _coconut_match_set_name_func  #146 (line in Coconut source)
                if (_coconut.issubclass)(like, complex):  #146 (line in Coconut source)

                    return _coconut_tail_call_of(complex)(func(False), func(True))  #146 (line in Coconut source)
                else:  #146 (line in Coconut source)
                    _coconut_match_check_2 = False  #146 (line in Coconut source)

        if not _coconut_match_check_2:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #147 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                    _coconut_match_check_2 = True  #147 (line in Coconut source)
            if _coconut_match_check_2:  #147 (line in Coconut source)
                like = _coconut_match_set_name_like  #147 (line in Coconut source)
                if (issubclass)(like, Proxy):  #147 (line in Coconut source)

                    return _coconut_tail_call_of(Proxy)()  #147 (line in Coconut source)
                else:  #147 (line in Coconut source)
                    _coconut_match_check_2 = False  #147 (line in Coconut source)

        if not _coconut_match_check_2:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  #148 (line in Coconut source)
                    _coconut_match_check_2 = True  #148 (line in Coconut source)
            if _coconut_match_check_2:  #148 (line in Coconut source)
                like = _coconut_match_set_name_like  #148 (line in Coconut source)

                raise TypeError(  #149 (line in Coconut source)
                    f"tabulate needs a value to be like, rather than the type {like.__name__}")  #150 (line in Coconut source)



        if _coconut_match_check_2 is False:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tabulate_type', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)




def tabulated(like: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #154 (line in Coconut source)
    """
    tabulated :: (Representable f, Representable g) => Iso (Rep f -> a) (Rep g -> b) (f a) (g b)
    -- as an optic of Control.Lens
    """  #158 (line in Coconut source)
    return _coconut_lambda_partial(dimap, _coconut_partial(tabulate, like), _coconut_lambda_partial(fmap, lambda xs: _coconut_partial(index, xs)))  #159 (line in Coconut source)


# What a Representable functor can do by way of its positions, whether or not
#  it has the instances for it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulated)  #154 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def fmapRep(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #166 (line in Coconut source)
    """
    fmapRep :: Representable f => (a -> b) -> f a -> f b
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, _coconut_base_compose(_coconut_partial(index, xs), (func, 0, False)))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapRep)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def pureRep(like: T.Any, x: T.Any) -> T.Any:  #173 (line in Coconut source)
    """
    pureRep :: Representable f => a -> f a
    -- pureRep(V2, 0) == V2(0, 0)
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(like, const(x))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pureRep)  #173 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def bindRep(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #181 (line in Coconut source)
    """
    bindRep :: Representable f => f a -> (a -> f b) -> f b
    -- the diagonal: what's at each position of func's result for what's there
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, lambda position: index(func(index(xs, position)), position))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindRep)  #181 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def mfixRep(like: T.Any, func: _coconut.typing.Callable[[_coconut.typing.Callable[[], T.Any]], T.Any]) -> T.Any:  #189 (line in Coconut source)
    """
    mfixRep :: Representable f => (a -> f a) -> f a
    -- func gets a thunk (as with mfix) for what's at the position being worked out
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(like, lambda position: fix(lambda rec: index(func(rec), position)))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mfixRep)  #189 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def apRep(fs: T.Any, xs: T.Any) -> T.Any:  #197 (line in Coconut source)
    """
    apRep :: Representable f => f (a -> b) -> f a -> f b
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(mzipWithRep)((_coconut_back_pipe), fs, xs)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apRep)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def mzipWithRep(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #204 (line in Coconut source)
    """
    mzipWithRep :: Representable f => (a -> b -> c) -> f a -> f b -> f c
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, lambda position: func(index(xs, position), index(ys, position)))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mzipWithRep)  #204 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def mzipRep(xs: T.Any, ys: T.Any) -> T.Any:  #211 (line in Coconut source)
    """
    mzipRep :: Representable f => f a -> f b -> f (a, b)
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(mzipWithRep)((_coconut_comma_op), xs, ys)  #215 (line in Coconut source)


#: liftR2 :: Representable f => (a -> b -> c) -> f a -> f b -> f c
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mzipRep)  #211 (line in Coconut source)


liftR2 = mzipWithRep  #219 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def liftR3(  #222 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #223 (line in Coconut source)
    xs: T.Any,  #224 (line in Coconut source)
    ys: T.Any,  #225 (line in Coconut source)
    zs: T.Any  #226 (line in Coconut source)
    ) -> T.Any:  #227 (line in Coconut source)
    """
    liftR3 :: Representable f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(  #231 (line in Coconut source)
        xs,  #232 (line in Coconut source)
        lambda position: func(index(xs, position), index(ys, position), index(zs, position)))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftR3)  #222 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def askRep(like: T.Any) -> T.Any:  #237 (line in Coconut source)
    """
    askRep :: Representable f => f (Rep f)
    -- each position at itself: askRep(V2) == V2("x", "y")
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(like, ident)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(askRep)  #237 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def localRep(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #245 (line in Coconut source)
    """
    localRep :: Representable f => (Rep f -> Rep f) -> f a -> f a
    -- rearranges a functor by where each position gets its value from
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, _coconut_base_compose(func, (_coconut_partial(index, xs), 0, False)))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localRep)  #245 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def distributeRep(xss: T.Any, like: T.Any=None) -> T.Any:  #253 (line in Coconut source)
    """
    distributeRep :: (Representable f, Functor w) => w (f a) -> f (w a)
    -- a functor of tables as a table of functors; like is only needed if
    --  xss is empty, or can't be folded
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(collectRep)(ident, xss, like)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distributeRep)  #253 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def collectRep(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any, like: T.Any=None) -> T.Any:  #262 (line in Coconut source)
    """
    collectRep :: (Representable f, Functor w) => (a -> f b) -> w a -> f (w b)
    """  #265 (line in Coconut source)
    tables = fmap(func, xs)  #266 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(  #267 (line in Coconut source)
        like if like is not None else _any_of(tables),  #268 (line in Coconut source)
        lambda position: fmap(_coconut_complex_partial(index, {1: position}, 2, ()), tables))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collectRep)  #262 (line in Coconut source)


def _any_of(xss: T.Any) -> T.Any:  #273 (line in Coconut source)
    """One of the functors in a functor of them."""  #274 (line in Coconut source)
    if callable(xss) or not (found := list(_coconut_iter_getitem(toList(xss), _coconut.slice(None, 1)))):  #275 (line in Coconut source)
        raise TypeError(  #276 (line in Coconut source)
            "distribute needs like=, a value of the functor inside, when there isn't one to look at")  #277 (line in Coconut source)
    return found[0]  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_of)  #273 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def duplicateRepBy(plus: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #282 (line in Coconut source)
    """
    duplicateRepBy :: Representable f => (Rep f -> Rep f -> Rep f) -> f a -> f (f a)
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(extendRepBy)(plus, ident, xs)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duplicateRepBy)  #282 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def extendRepBy(  #289 (line in Coconut source)
    plus: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #290 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #291 (line in Coconut source)
    xs: T.Any  #292 (line in Coconut source)
    ) -> T.Any:  #293 (line in Coconut source)
    """
    extendRepBy :: Representable f => (Rep f -> Rep f -> Rep f) -> (f a -> b) -> f a -> f b
    -- func of the whole table as seen from each position, where plus moves from one by another
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, lambda here: func(tabulate(xs, lambda offset: index(xs, plus(here, offset)))))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extendRepBy)  #289 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def extractRepBy(position: T.Any, xs: T.Any) -> T.Any:  #301 (line in Coconut source)
    """
    extractRepBy :: Representable f => Rep f -> f a -> a
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(index)(xs, position)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractRepBy)  #301 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def duplicateRep(xs: T.Any) -> T.Any:  #308 (line in Coconut source)
    """
    duplicateRep :: (Representable f, Monoid (Rep f)) => f a -> f (f a)
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(duplicateRepBy)(mappend, xs)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duplicateRep)  #308 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def extendRep(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #315 (line in Coconut source)
    """
    extendRep :: (Representable f, Monoid (Rep f)) => (f a -> b) -> f a -> f b
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(extendRepBy)(mappend, func, xs)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extendRep)  #315 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def extractRep(xs: T.Any) -> T.Any:  #322 (line in Coconut source)
    """
    extractRep :: (Representable f, Monoid (Rep f)) => f a -> a
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(index)(xs, mempty)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractRep)  #322 (line in Coconut source)


duplicatedRep = duplicateRep  #329 (line in Coconut source)
extendedRep = extendRep  #330 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def imapRep(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #333 (line in Coconut source)
    """
    imapRep :: Representable r => (Rep r -> a -> a') -> r a -> r a'
    -- imapRep((,), V2(1, 2)) == V2(("x", 1), ("y", 2))
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, lambda position: func(position, index(xs, position)))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapRep)  #333 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def ifoldMapRep(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #341 (line in Coconut source)
    """
    ifoldMapRep :: (Representable r, Foldable r, Monoid m) => (Rep r -> a -> m) -> r a -> m
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(ident, imapRep(func, xs))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldMapRep)  #341 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def itraverseRep(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #348 (line in Coconut source)
    """
    itraverseRep :: (Representable r, Traversable r, Applicative f) => (Rep r -> a -> f a') -> r a -> f (r a')
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)(imapRep(func, xs))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(itraverseRep)  #348 (line in Coconut source)


class Co(_coconut.collections.namedtuple("Co", ('unCo',)), Wrapper, Monadic[T.Any]):  #355 (line in Coconut source)
    """
    newtype Co f a = Co {unCo :: f a}
    -- a Representable functor as an Applicative, a Monad, a MonadReader
    --  whose environment is the position, and (if positions are a Monoid) a
    --  Comonad: liftA2((+), Co(V2(1, 2)), Co(V2(3, 4))) == Co(V2(4, 6))
    """  #361 (line in Coconut source)

    __slots__ = ()  #355 (line in Coconut source)
    _coconut_is_data = True  #355 (line in Coconut source)
    __match_args__ = ('unCo',)  #355 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #355 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #355 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #355 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #355 (line in Coconut source)
    def __eq__(self, other):  #355 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #355 (line in Coconut source)
    def __hash__(self):  #355 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #355 (line in Coconut source)
    if not TYPE_CHECKING:  #355 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #355 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #355 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #355 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #355 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #355 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unCo,) = _coconut.data_field_getters(1)  #355 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #355 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #355 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #355 (line in Coconut source)
        __iter_getitem__ = None  #355 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Co:  #363 (line in Coconut source)
        return Co(fmapRep(func, self.unCo))  #363 (line in Coconut source)

    # (not static: only a value says which functor it is)

    def __pure__(self, x: T.Any) -> Co:  # type: ignore[override]  #366 (line in Coconut source)
        return Co(pureRep(self.unCo, x))  # type: ignore[override]  #366 (line in Coconut source)


    def __ap__(self, other: Co) -> Co:  #368 (line in Coconut source)
        return Co(apRep(self.unCo, other.unCo))  #368 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[T.Any], Co]) -> Co:  #370 (line in Coconut source)
        return Co(  #370 (line in Coconut source)
            bindRep(self.unCo, lambda x: ((asTypeOf)(func(x), self)).unCo))  #371 (line in Coconut source)


    def __local__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Co:  #374 (line in Coconut source)
        return Co(localRep(func, self.unCo))  #374 (line in Coconut source)


    @_coconut_tco  #376 (line in Coconut source)
    def __extract__(self) -> T.Any:  #376 (line in Coconut source)
        return _coconut_tail_call_of(extractRep)(self.unCo)  #376 (line in Coconut source)


    def __extend__(self, func: _coconut.typing.Callable[[Co], T.Any]) -> Co:  #378 (line in Coconut source)
        return Co(extendRep(_coconut_base_compose(Co, (func, 0, False)), self.unCo))  #378 (line in Coconut source)


    def __lower__(self) -> T.Any:  #380 (line in Coconut source)
        return self.unCo  #380 (line in Coconut source)


    @_coconut_tco  #382 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #382 (line in Coconut source)
        return _coconut_tail_call_of(toList)(self.unCo)  #382 (line in Coconut source)


    @_coconut_tco  #384 (line in Coconut source)
    def __indexRep__(self, position: T.Any) -> T.Any:  #384 (line in Coconut source)
        return _coconut_tail_call_of(index)(self.unCo, position)  #384 (line in Coconut source)


    def __tabulate__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Co:  #386 (line in Coconut source)
        return Co(tabulate(self.unCo, func))  #386 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unCo',))  #386 (line in Coconut source)

unCo = ((lambda _coconut_obj: _coconut_obj.unCo) if TYPE_CHECKING else _coconut.operator.attrgetter("unCo"))  #389 (line in Coconut source)


__all__ = [  #392 (line in Coconut source)
    "Representable",  #393 (line in Coconut source)
    "pureRep",  #394 (line in Coconut source)
    "index",  #395 (line in Coconut source)
    "tabulate",  #396 (line in Coconut source)
    "tabulated",  #397 (line in Coconut source)
    "fmapRep",  #398 (line in Coconut source)
    "bindRep",  #399 (line in Coconut source)
    "mfixRep",  #400 (line in Coconut source)
    "apRep",  #401 (line in Coconut source)
    "mzipWithRep",  #402 (line in Coconut source)
    "mzipRep",  #403 (line in Coconut source)
    "liftR2",  #404 (line in Coconut source)
    "liftR3",  #405 (line in Coconut source)
    "askRep",  #406 (line in Coconut source)
    "localRep",  #407 (line in Coconut source)
    "distributeRep",  #408 (line in Coconut source)
    "collectRep",  #409 (line in Coconut source)
    "duplicateRepBy",  #410 (line in Coconut source)
    "extendRepBy",  #411 (line in Coconut source)
    "extractRepBy",  #412 (line in Coconut source)
    "duplicateRep",  #413 (line in Coconut source)
    "extendRep",  #414 (line in Coconut source)
    "extractRep",  #415 (line in Coconut source)
    "duplicatedRep",  #416 (line in Coconut source)
    "extendedRep",  #417 (line in Coconut source)
    "imapRep",  #418 (line in Coconut source)
    "ifoldMapRep",  #419 (line in Coconut source)
    "itraverseRep",  #420 (line in Coconut source)
    "Co",  #421 (line in Coconut source)
    "unCo"]  #422 (line in Coconut source)
