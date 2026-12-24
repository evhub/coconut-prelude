#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x82f38ed0

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #26 (line in Coconut source)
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
def _(tp: T.Any) -> None:  #61 (line in Coconut source)
    if not (hasattr)(tp, "_fields"):  #62 (line in Coconut source)
        raise TypeError(f"can only derive Representable for a type with one constructor, unlike {tp.__name__}")  #63 (line in Coconut source)
    _set_attr(tp, "__indexRep__", lambda self, position: getattr(self, position))  #64 (line in Coconut source)
    _set_attr(tp, "__tabulate__", staticmethod(lambda func: tp(*map(func, tp._fields))))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_)  #60 (line in Coconut source)


if TYPE_CHECKING:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def index(xs: T.Any, position: T.Any) -> T.Any:  #68 (line in Coconut source)
        """
    index :: Representable f => f a -> Rep f -> a
    -- what's at a position
    """  #68 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Reverse, 'Reverse', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Backwards, 'Backwards', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, IdentityT, 'IdentityT', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, TracedT, 'TracedT', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Proxy, 'Proxy', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_xs_0 = xs  #74 (line in Coconut source)
        _coconut_case_position_0 = position  #74 (line in Coconut source)
        if (defines)(_coconut_case_xs_0, "__indexRep__"):  #74 (line in Coconut source)
            return method(_coconut_case_xs_0, "__indexRep__")(_coconut_case_position_0)  #74 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Newtype, _coconut.typing.cast(Newtype, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #75 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  #75 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #75 (line in Coconut source)
            return _coconut_case_xs_1.unwrap()  #75 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(complex, _coconut.typing.cast(complex, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #76 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_1):  #76 (line in Coconut source)
            z = _coconut_sentinel  #76 (line in Coconut source)
            return z.imag if position else z.real  #76 (line in Coconut source)
        _coconut_case_item_0 = xs  #77 (line in Coconut source)
        _coconut_case_item_1 = position  #77 (line in Coconut source)
        if _coconut.bool():  #77 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Compose)  #77 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #77 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #77 (line in Coconut source)
            xss = _coconut.fields_of(Compose)(_coconut_case_item_0)[0]  #77 (line in Coconut source)
            _coconut_case_i_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
            j = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
            return index(index(xss, _coconut_case_i_0), j)  #77 (line in Coconut source)
        _coconut_case_item_2 = xs  #78 (line in Coconut source)
        _coconut_case_item_3 = position  #78 (line in Coconut source)
        if _coconut.bool():  #78 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Pair)  #78 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Left)  #78 (line in Coconut source)
            _coconut_case_xs_2 = _coconut.fields_of(Pair)(_coconut_case_item_2)[0]  #78 (line in Coconut source)
            _coconut_case_i_1 = _coconut.fields_of(Left)(_coconut_case_item_3)[0]  #78 (line in Coconut source)
            return index(_coconut_case_xs_2, _coconut_case_i_1)  #78 (line in Coconut source)
        _coconut_case_item_4 = xs  #79 (line in Coconut source)
        _coconut_case_item_5 = position  #79 (line in Coconut source)
        if _coconut.bool():  #79 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Pair)  #79 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Right)  #79 (line in Coconut source)
            _coconut_case_xs_3 = _coconut.fields_of(Pair)(_coconut_case_item_4)[1]  #79 (line in Coconut source)
            _coconut_case_i_2 = _coconut.fields_of(Right)(_coconut_case_item_5)[0]  #79 (line in Coconut source)
            return index(_coconut_case_xs_3, _coconut_case_i_2)  #79 (line in Coconut source)
        if _coconut.isinstance(xs, Reverse):  #80 (line in Coconut source)
            _coconut_case_position_1 = _coconut_sentinel  #80 (line in Coconut source)
            _coconut_case_xs_4 = _coconut.fields_of(Reverse)(xs)[0]  #80 (line in Coconut source)
            return index(_coconut_case_xs_4, _coconut_case_position_1)  #80 (line in Coconut source)
        if _coconut.isinstance(xs, Backwards):  #81 (line in Coconut source)
            _coconut_case_position_2 = _coconut_sentinel  #81 (line in Coconut source)
            _coconut_case_xs_5 = _coconut.fields_of(Backwards)(xs)[0]  #81 (line in Coconut source)
            return index(_coconut_case_xs_5, _coconut_case_position_2)  #81 (line in Coconut source)
        if _coconut.isinstance(xs, IdentityT):  #82 (line in Coconut source)
            _coconut_case_position_3 = _coconut_sentinel  #82 (line in Coconut source)
            _coconut_case_xs_6 = _coconut.fields_of(IdentityT)(xs)[0]  #82 (line in Coconut source)
            return index(_coconut_case_xs_6, _coconut_case_position_3)  #82 (line in Coconut source)
        _coconut_case_item_6 = xs  #83 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(ReaderT, _coconut.typing.cast(ReaderT, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #83 (line in Coconut source)
        _coconut_case_item_7 = position  #83 (line in Coconut source)
        if _coconut.bool():  #83 (line in Coconut source)
            m = _coconut_sentinel  #83 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_6, _coconut_case_instance_2)  #83 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #83 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #83 (line in Coconut source)
            _coconut_case_e_0 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
            _coconut_case_position_4 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
            return index(runReaderT(m, _coconut_case_e_0), _coconut_case_position_4)  #83 (line in Coconut source)
        _coconut_case_item_8 = xs  #84 (line in Coconut source)
        _coconut_case_item_9 = position  #84 (line in Coconut source)
        if _coconut.bool():  #84 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, TracedT)  #84 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #84 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 2  #84 (line in Coconut source)
            _coconut_case_w_0 = _coconut.fields_of(TracedT)(_coconut_case_item_8)[0]  #84 (line in Coconut source)
            _coconut_case_e_1 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #84 (line in Coconut source)
            _coconut_case_position_5 = _coconut_case_item_9[1]  # pyright: ignore[reportGeneralTypeIssues]  #84 (line in Coconut source)
            return index(_coconut_case_w_0, _coconut_case_position_5)(_coconut_case_e_1)  #84 (line in Coconut source)
        _coconut_case_item_10 = xs  #85 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Cofree, _coconut.typing.cast(Cofree, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #85 (line in Coconut source)
        _coconut_case_item_11 = position  #85 (line in Coconut source)
        if _coconut.bool():  #85 (line in Coconut source)
            _coconut_case_w_1 = _coconut_sentinel  #85 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_3)  #85 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes))  #85 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 0  #85 (line in Coconut source)
            return _coconut_case_w_1.head  #85 (line in Coconut source)
        _coconut_case_item_12 = xs  #86 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Cofree, _coconut.typing.cast(Cofree, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #86 (line in Coconut source)
        _coconut_case_item_13 = position  #86 (line in Coconut source)
        if _coconut.bool():  #86 (line in Coconut source)
            _coconut_case_w_2 = _coconut_sentinel  #86 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_12, _coconut_case_instance_4)  #86 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #86 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) >= 1  #86 (line in Coconut source)
            step = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
            steps = _coconut.list(_coconut_case_item_13)[1:]  #86 (line in Coconut source)
            return index(index(_coconut_case_w_2.tail, step), tuple(steps))  #86 (line in Coconut source)
        if _coconut.isinstance(xs, Proxy):  #87 (line in Coconut source)
            _coconut_case_position_6 = _coconut_sentinel  #87 (line in Coconut source)
            return absurd(_coconut_case_position_6)  #87 (line in Coconut source)
        _coconut_case_xs_7 = _coconut_case_position_7 = _coconut_sentinel  #88 (line in Coconut source)
        if callable(_coconut_case_xs_7):  #88 (line in Coconut source)
            return _coconut_case_xs_7(_coconut_case_position_7)  #88 (line in Coconut source)
        _coconut_case_xs_8 = _coconut_sentinel  #89 (line in Coconut source)
        return noInstance("Representable", _coconut_case_xs_8)  #89 (line in Coconut source)


else:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    @_coconut_match_params('0 xs, position', {"xs": 'T.Any', "position": 'T.Any', "return": 'T.Any'})  #72 (line in Coconut source)
    def index(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)
        """
    index :: Representable f => f a -> Rep f -> a
    -- what's at a position
    """  #68 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #68 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #68 (line in Coconut source)
        while True:  #68 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #68 (line in Coconut source)
            if not _coconut_match_check_0:  #74 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #74 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #74 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_0  #74 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_match_temp_1  #74 (line in Coconut source)
                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                        _coconut_match_check_0 = True  #74 (line in Coconut source)
                if _coconut_match_check_0:  #74 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #74 (line in Coconut source)
                    position = _coconut_match_set_name_position  #74 (line in Coconut source)
                    if (defines)(xs, "__indexRep__"):  #74 (line in Coconut source)

                        return _coconut_tail_call_of(method(xs, "__indexRep__"))(position)  #74 (line in Coconut source)
                    else:  #74 (line in Coconut source)
                        _coconut_match_check_0 = False  #74 (line in Coconut source)

            if not _coconut_match_check_0:  #75 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #75 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #75 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], Newtype):  #75 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_args[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                if _coconut_match_check_0:  #75 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #75 (line in Coconut source)

                    return _coconut_tail_call_of(xs.unwrap)()  #75 (line in Coconut source)

            if not _coconut_match_check_0:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #76 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #76 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, complex):  #76 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_2  #76 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_3  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
                if _coconut_match_check_0:  #76 (line in Coconut source)
                    z = _coconut_match_set_name_z  #76 (line in Coconut source)
                    position = _coconut_match_set_name_position  #76 (line in Coconut source)

                    return z.imag if position else z.real  #76 (line in Coconut source)

            if not _coconut_match_check_0:  #77 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
                if _coconut_match_args_len == 2:  #77 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #77 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #77 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_4, Compose)) and ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #77 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_5[0]  #77 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_5[1]  #77 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_xss = _coconut_match_temp_6[0]  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_0 = True  #77 (line in Coconut source)
                if _coconut_match_check_0:  #77 (line in Coconut source)
                    xss = _coconut_match_set_name_xss  #77 (line in Coconut source)
                    i = _coconut_match_set_name_i  #77 (line in Coconut source)
                    j = _coconut_match_set_name_j  #77 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #77 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def index:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #77 (line in Coconut source)

                    try:  #77 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #77 (line in Coconut source)
                    except _coconut.NameError:  #77 (line in Coconut source)
                        _coconut_tre_check_0 = False  #77 (line in Coconut source)
                    if _coconut_tre_check_0:  #77 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(index(xss, i), j)  #77 (line in Coconut source)
                        continue  #77 (line in Coconut source)
                    else:  #77 (line in Coconut source)
                        return _coconut_tail_call_of(index)(index(xss, i), j)  #77 (line in Coconut source)


            if not _coconut_match_check_0:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
                if _coconut_match_args_len == 2:  #78 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #78 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #78 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_7, Pair)) and (_coconut.isinstance(_coconut_match_temp_8, Left)):  #78 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Left, 'Left', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #78 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_9[0]  #78 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_10[0]  #78 (line in Coconut source)
                            if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                _coconut_match_check_0 = True  #78 (line in Coconut source)
                if _coconut_match_check_0:  #78 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #78 (line in Coconut source)
                    i = _coconut_match_set_name_i  #78 (line in Coconut source)

                    try:  #78 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #78 (line in Coconut source)
                    except _coconut.NameError:  #78 (line in Coconut source)
                        _coconut_tre_check_0 = False  #78 (line in Coconut source)
                    if _coconut_tre_check_0:  #78 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(xs, i)  #78 (line in Coconut source)
                        continue  #78 (line in Coconut source)
                    else:  #78 (line in Coconut source)
                        return _coconut_tail_call_of(index)(xs, i)  #78 (line in Coconut source)


            if not _coconut_match_check_0:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
                if _coconut_match_args_len == 2:  #79 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #79 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #79 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_11, Pair)) and (_coconut.isinstance(_coconut_match_temp_12, Right)):  #79 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                        if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #79 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_13[1]  #79 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_14[0]  #79 (line in Coconut source)
                            if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                _coconut_match_check_0 = True  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #79 (line in Coconut source)
                    i = _coconut_match_set_name_i  #79 (line in Coconut source)

                    try:  #79 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #79 (line in Coconut source)
                    except _coconut.NameError:  #79 (line in Coconut source)
                        _coconut_tre_check_0 = False  #79 (line in Coconut source)
                    if _coconut_tre_check_0:  #79 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(xs, i)  #79 (line in Coconut source)
                        continue  #79 (line in Coconut source)
                    else:  #79 (line in Coconut source)
                        return _coconut_tail_call_of(index)(xs, i)  #79 (line in Coconut source)


            if not _coconut_match_check_0:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #80 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #80 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Reverse):  #80 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, Reverse, 'Reverse', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_16  #80 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #80 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_17[0]  #80 (line in Coconut source)
                            if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                _coconut_match_check_0 = True  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #80 (line in Coconut source)
                    position = _coconut_match_set_name_position  #80 (line in Coconut source)

                    try:  #80 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #80 (line in Coconut source)
                    except _coconut.NameError:  #80 (line in Coconut source)
                        _coconut_tre_check_0 = False  #80 (line in Coconut source)
                    if _coconut_tre_check_0:  #80 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(xs, position)  #80 (line in Coconut source)
                        continue  #80 (line in Coconut source)
                    else:  #80 (line in Coconut source)
                        return _coconut_tail_call_of(index)(xs, position)  #80 (line in Coconut source)


            if not _coconut_match_check_0:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #81 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #81 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Backwards):  #81 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Backwards, 'Backwards', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_19  #81 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #81 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_20[0]  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #81 (line in Coconut source)
                    position = _coconut_match_set_name_position  #81 (line in Coconut source)

                    try:  #81 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #81 (line in Coconut source)
                    except _coconut.NameError:  #81 (line in Coconut source)
                        _coconut_tre_check_0 = False  #81 (line in Coconut source)
                    if _coconut_tre_check_0:  #81 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(xs, position)  #81 (line in Coconut source)
                        continue  #81 (line in Coconut source)
                    else:  #81 (line in Coconut source)
                        return _coconut_tail_call_of(index)(xs, position)  #81 (line in Coconut source)


            if not _coconut_match_check_0:  #82 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #82 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #82 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, IdentityT):  #82 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, IdentityT, 'IdentityT', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_22  #82 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #82 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_23[0]  #82 (line in Coconut source)
                            if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                _coconut_match_check_0 = True  #82 (line in Coconut source)
                if _coconut_match_check_0:  #82 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #82 (line in Coconut source)
                    position = _coconut_match_set_name_position  #82 (line in Coconut source)

                    try:  #82 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #82 (line in Coconut source)
                    except _coconut.NameError:  #82 (line in Coconut source)
                        _coconut_tre_check_0 = False  #82 (line in Coconut source)
                    if _coconut_tre_check_0:  #82 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(xs, position)  #82 (line in Coconut source)
                        continue  #82 (line in Coconut source)
                    else:  #82 (line in Coconut source)
                        return _coconut_tail_call_of(index)(xs, position)  #82 (line in Coconut source)


            if not _coconut_match_check_0:  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], ReaderT):  #83 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_args[0]  #83 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[1]  #83 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2):  #83 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_24[0]  #83 (line in Coconut source)
                            _coconut_match_set_name_position = _coconut_match_temp_24[1]  #83 (line in Coconut source)
                            if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                _coconut_match_check_0 = True  #83 (line in Coconut source)
                if _coconut_match_check_0:  #83 (line in Coconut source)
                    m = _coconut_match_set_name_m  #83 (line in Coconut source)
                    e = _coconut_match_set_name_e  #83 (line in Coconut source)
                    position = _coconut_match_set_name_position  #83 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #83 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def index:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)

                    try:  #83 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #83 (line in Coconut source)
                    except _coconut.NameError:  #83 (line in Coconut source)
                        _coconut_tre_check_0 = False  #83 (line in Coconut source)
                    if _coconut_tre_check_0:  #83 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(runReaderT(m, e), position)  #83 (line in Coconut source)
                        continue  #83 (line in Coconut source)
                    else:  #83 (line in Coconut source)
                        return _coconut_tail_call_of(index)(runReaderT(m, e), position)  #83 (line in Coconut source)


            if not _coconut_match_check_0:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
                if _coconut_match_args_len == 2:  #84 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #84 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #84 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_25, TracedT)) and ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2):  #84 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, TracedT, 'TracedT', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_26[0]  #84 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_26[1]  #84 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #84 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_27[0]  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_0 = True  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    w = _coconut_match_set_name_w  #84 (line in Coconut source)
                    e = _coconut_match_set_name_e  #84 (line in Coconut source)
                    position = _coconut_match_set_name_position  #84 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #84 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def index:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)

                    return _coconut_tail_call_of(index(w, position))(e)  #84 (line in Coconut source)

            if not _coconut_match_check_0:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("w" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], Cofree):  #85 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_args[0]  #85 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[1]  #85 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 0):  #85 (line in Coconut source)
                            if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                _coconut_match_check_0 = True  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)
                    w = _coconut_match_set_name_w  #85 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #85 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def index:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #85 (line in Coconut source)

                    return w.head  #85 (line in Coconut source)

            if not _coconut_match_check_0:  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("w" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                    if ((isinstance)(_coconut_match_args[0], Cofree)) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable))):  #86 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_args[0]  #86 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut.list(_coconut_match_args[1])  #86 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_29) >= 1:  #86 (line in Coconut source)
                            _coconut_match_set_name_step = _coconut_match_temp_29[0]  #86 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29[1:]  #86 (line in Coconut source)
                            _coconut_match_set_name_steps = _coconut_match_temp_30  #86 (line in Coconut source)
                            if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                _coconut_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    w = _coconut_match_set_name_w  #86 (line in Coconut source)
                    step = _coconut_match_set_name_step  #86 (line in Coconut source)
                    steps = _coconut_match_set_name_steps  #86 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #86 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def index:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)

                    try:  #86 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #86 (line in Coconut source)
                    except _coconut.NameError:  #86 (line in Coconut source)
                        _coconut_tre_check_0 = False  #86 (line in Coconut source)
                    if _coconut_tre_check_0:  #86 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(index(w.tail, step), tuple(steps))  #86 (line in Coconut source)
                        continue  #86 (line in Coconut source)
                    else:  #86 (line in Coconut source)
                        return _coconut_tail_call_of(index)(index(w.tail, step), tuple(steps))  #86 (line in Coconut source)


            if not _coconut_match_check_0:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #87 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Proxy):  #87 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, Proxy, 'Proxy', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_32  #87 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #87 (line in Coconut source)
                            if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    position = _coconut_match_set_name_position  #87 (line in Coconut source)

                    return _coconut_tail_call_of(absurd)(position)  #87 (line in Coconut source)

            if not _coconut_match_check_0:  #88 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #88 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #88 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_34  #88 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_match_temp_35  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_0 = True  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #88 (line in Coconut source)
                    position = _coconut_match_set_name_position  #88 (line in Coconut source)
                    if callable(xs):  #88 (line in Coconut source)

                        return _coconut_tail_call_of(xs)(position)  #88 (line in Coconut source)
                    else:  #88 (line in Coconut source)
                        _coconut_match_check_0 = False  #88 (line in Coconut source)

            if not _coconut_match_check_0:  #89 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #89 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_args[0]  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_0 = True  #89 (line in Coconut source)
                if _coconut_match_check_0:  #89 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #89 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Representable", xs)  #89 (line in Coconut source)



            if _coconut_match_check_0 is False:  #68 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def index:', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)
            return None  #68 (line in Coconut source)

    _coconut_recursive_func_0 = index  #68 (line in Coconut source)



if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def tabulate(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #92 (line in Coconut source)
        """
    tabulate :: Representable f => (Rep f -> a) -> f a
    -- func at each position, in the same functor as like (or like itself, if it's a type)
    """  #92 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Reverse, 'Reverse', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Backwards, 'Backwards', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, IdentityT, 'IdentityT', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, TracedT, 'TracedT', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_like_0 = like  #98 (line in Coconut source)
        if (defines)(_coconut_case_like_0, "__tabulate__") and not _is_unbound(_coconut_case_like_0):  #98 (line in Coconut source)
            return method(_coconut_case_like_0, "__tabulate__")(func)  #99 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
        if _coconut.is_instance(like, _coconut_case_instance_5):  #100 (line in Coconut source)
            _coconut_case_like_1 = _coconut_sentinel  #100 (line in Coconut source)
            return _tabulate_type(_coconut_case_like_1, func)  #100 (line in Coconut source)
        _coconut_case_item_14 = like  #101 (line in Coconut source)
        if _coconut.bool():  #101 (line in Coconut source)
            _coconut_case_like_2 = _coconut_sentinel  #101 (line in Coconut source)
            return _tabulate_type(type(_coconut_case_like_2), func)  #101 (line in Coconut source)
        if _coconut.isinstance(like, Compose):  #102 (line in Coconut source)
            xss = _coconut.fields_of(Compose)(like)[0]  #102 (line in Coconut source)
            return Compose(tabulate(xss, lambda i: tabulate(index(xss, i), lambda j: func((i, j)))))  #103 (line in Coconut source)
        if _coconut.isinstance(like, Pair):  #104 (line in Coconut source)
            _coconut_case_xs_9 = _coconut.fields_of(Pair)(like)[0]  #104 (line in Coconut source)
            ys = _coconut.fields_of(Pair)(like)[1]  #104 (line in Coconut source)
            return Pair(tabulate(_coconut_case_xs_9, _coconut_base_compose(Left, (func, 0, False))), tabulate(ys, _coconut_base_compose(Right, (func, 0, False))))  #104 (line in Coconut source)
        if _coconut.isinstance(like, Reverse):  #105 (line in Coconut source)
            _coconut_case_xs_10 = _coconut.fields_of(Reverse)(like)[0]  #105 (line in Coconut source)
            return Reverse(tabulate(_coconut_case_xs_10, func))  #105 (line in Coconut source)
        if _coconut.isinstance(like, Backwards):  #106 (line in Coconut source)
            _coconut_case_xs_11 = _coconut.fields_of(Backwards)(like)[0]  #106 (line in Coconut source)
            return Backwards(tabulate(_coconut_case_xs_11, func))  #106 (line in Coconut source)
        if _coconut.isinstance(like, IdentityT):  #107 (line in Coconut source)
            _coconut_case_xs_12 = _coconut.fields_of(IdentityT)(like)[0]  #107 (line in Coconut source)
            return IdentityT(tabulate(_coconut_case_xs_12, func))  #107 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(ReaderT, _coconut.typing.cast(ReaderT, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #108 (line in Coconut source)
        if _coconut.is_instance(like, _coconut_case_instance_6):  #108 (line in Coconut source)
            _coconut_case_like_3 = _coconut_sentinel  #108 (line in Coconut source)
            return ReaderT(lambda e: tabulate(runReaderT(_coconut_case_like_3, e), lambda position: func((e, position))))  #109 (line in Coconut source)
        if _coconut.isinstance(like, TracedT):  #110 (line in Coconut source)
            w = _coconut.fields_of(TracedT)(like)[0]  #110 (line in Coconut source)
            return TracedT(tabulate(w, lambda position: lambda e: func((e, position))))  #110 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Cofree, _coconut.typing.cast(Cofree, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #111 (line in Coconut source)
        if _coconut.is_instance(like, _coconut_case_instance_7):  #111 (line in Coconut source)
            _coconut_case_like_4 = _coconut_sentinel  #111 (line in Coconut source)
            return Cofree.lazy(func(()), lambda: tabulate(_coconut_case_like_4.tail, lambda step: tabulate(_coconut_case_like_4, lambda steps: func((step, *steps)))))  #112 (line in Coconut source)
        _coconut_case_like_5 = _coconut_sentinel  #113 (line in Coconut source)
        if callable(_coconut_case_like_5):  #113 (line in Coconut source)
            return func  #113 (line in Coconut source)
        _coconut_case_like_6 = _coconut_sentinel  #114 (line in Coconut source)
        return noInstance("Representable", _coconut_case_like_6)  #114 (line in Coconut source)


else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_match_params('0 like, func', {"like": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #96 (line in Coconut source)
    def tabulate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
        """
    tabulate :: Representable f => (Rep f -> a) -> f a
    -- func at each position, in the same functor as like (or like itself, if it's a type)
    """  #92 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not _coconut_match_check_1:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #98 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #98 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_36  #98 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_37  #98 (line in Coconut source)
                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                    _coconut_match_check_1 = True  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)
                like = _coconut_match_set_name_like  #98 (line in Coconut source)
                func = _coconut_match_set_name_func  #98 (line in Coconut source)
                if (defines)(like, "__tabulate__") and not _is_unbound(like):  #98 (line in Coconut source)

                    return _coconut_tail_call_of(method(like, "__tabulate__"))(func)  #99 (line in Coconut source)
                else:  #98 (line in Coconut source)
                    _coconut_match_check_1 = False  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #100 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #100 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_38, type):  #100 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_38  #100 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_39  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                like = _coconut_match_set_name_like  #100 (line in Coconut source)
                func = _coconut_match_set_name_func  #100 (line in Coconut source)

                return _coconut_tail_call_of(_tabulate_type)(like, func)  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #101 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #101 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_40, (Newtype, complex, Proxy)):  #101 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_40  #101 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_41  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_1 = True  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                like = _coconut_match_set_name_like  #101 (line in Coconut source)
                func = _coconut_match_set_name_func  #101 (line in Coconut source)

                return _coconut_tail_call_of(_tabulate_type)(type(like), func)  #101 (line in Coconut source)

        if not _coconut_match_check_1:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #102 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Compose):  #102 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_43  #102 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_xss = _coconut_match_temp_44[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #102 (line in Coconut source)
                func = _coconut_match_set_name_func  #102 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(tabulate(xss, lambda i: tabulate(index(xss, i), lambda j: func((i, j)))))  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #104 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Pair):  #104 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_46  #104 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_47[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_47[1]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #104 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #104 (line in Coconut source)
                func = _coconut_match_set_name_func  #104 (line in Coconut source)

                return _coconut_tail_call_of(Pair)(tabulate(xs, _coconut_base_compose(Left, (func, 0, False))), tabulate(ys, _coconut_base_compose(Right, (func, 0, False))))  #104 (line in Coconut source)

        if not _coconut_match_check_1:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #105 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Reverse):  #105 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_48, Reverse, 'Reverse', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_49  #105 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_50[0]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_1 = True  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #105 (line in Coconut source)
                func = _coconut_match_set_name_func  #105 (line in Coconut source)

                return _coconut_tail_call_of(Reverse)(tabulate(xs, func))  #105 (line in Coconut source)

        if not _coconut_match_check_1:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #106 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Backwards):  #106 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_51, Backwards, 'Backwards', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_52  #106 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_53[0]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #106 (line in Coconut source)
                func = _coconut_match_set_name_func  #106 (line in Coconut source)

                return _coconut_tail_call_of(Backwards)(tabulate(xs, func))  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, IdentityT):  #107 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_54, IdentityT, 'IdentityT', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_55  #107 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_56[0]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #107 (line in Coconut source)
                func = _coconut_match_set_name_func  #107 (line in Coconut source)

                return _coconut_tail_call_of(IdentityT)(tabulate(xs, func))  #107 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #108 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #108 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_57, ReaderT):  #108 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_57  #108 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_58  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_1 = True  #108 (line in Coconut source)
            if _coconut_match_check_1:  #108 (line in Coconut source)
                like = _coconut_match_set_name_like  #108 (line in Coconut source)
                func = _coconut_match_set_name_func  #108 (line in Coconut source)

                return _coconut_tail_call_of(ReaderT)(lambda e: tabulate(runReaderT(like, e), lambda position: func((e, position))))  #109 (line in Coconut source)

        if not _coconut_match_check_1:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, TracedT):  #110 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_59, TracedT, 'TracedT', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_60  #110 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_61[0]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)
                w = _coconut_match_set_name_w  #110 (line in Coconut source)
                func = _coconut_match_set_name_func  #110 (line in Coconut source)

                return _coconut_tail_call_of(TracedT)(tabulate(w, lambda position: lambda e: func((e, position))))  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #111 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #111 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_62, Cofree):  #111 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_62  #111 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_63  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_1 = True  #111 (line in Coconut source)
            if _coconut_match_check_1:  #111 (line in Coconut source)
                like = _coconut_match_set_name_like  #111 (line in Coconut source)
                func = _coconut_match_set_name_func  #111 (line in Coconut source)

                return _coconut_tail_call_of(Cofree.lazy)(func(()), lambda: tabulate(like.tail, lambda step: tabulate(like, lambda steps: func((step, *steps)))))  #112 (line in Coconut source)

        if not _coconut_match_check_1:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #113 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #113 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_64  #113 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_65  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_1 = True  #113 (line in Coconut source)
            if _coconut_match_check_1:  #113 (line in Coconut source)
                like = _coconut_match_set_name_like  #113 (line in Coconut source)
                func = _coconut_match_set_name_func  #113 (line in Coconut source)
                if callable(like):  #113 (line in Coconut source)

                    return func  #113 (line in Coconut source)
                else:  #113 (line in Coconut source)
                    _coconut_match_check_1 = False  #113 (line in Coconut source)

        if not _coconut_match_check_1:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                like = _coconut_match_set_name_like  #114 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Representable", like)  #114 (line in Coconut source)



        if _coconut_match_check_1 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def tabulate:', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




def _is_unbound(like: T.Any) -> bool:  #117 (line in Coconut source)
    """Whether like is a type whose __tabulate__ needs one of its values."""  #118 (line in Coconut source)
    return (isinstance)(like, type) and (isinstance)(_getattr_static(like, "__tabulate__", None), _FunctionType)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_unbound)  #117 (line in Coconut source)


if TYPE_CHECKING:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def _tabulate_type(like: type, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #122 (line in Coconut source)

        if (issubclass)(like, Newtype):  #124 (line in Coconut source)
            return T.cast(T.Any, like)(func(()))  #124 (line in Coconut source)
        if (issubclass)(like, complex):  #125 (line in Coconut source)
            return complex(func(False), func(True))  #125 (line in Coconut source)
        if (issubclass)(like, Proxy):  #126 (line in Coconut source)
            return Proxy()  #126 (line in Coconut source)
        raise TypeError(f"tabulate needs a value to be like, rather than the type {like.__name__}")  #128 (line in Coconut source)


else:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_match_params('0 like, func', {"like": 'type', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #123 (line in Coconut source)
    def _tabulate_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #122 (line in Coconut source)
        if not _coconut_match_check_2:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #124 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #124 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_66  #124 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_67  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_2 = True  #124 (line in Coconut source)
            if _coconut_match_check_2:  #124 (line in Coconut source)
                like = _coconut_match_set_name_like  #124 (line in Coconut source)
                func = _coconut_match_set_name_func  #124 (line in Coconut source)
                if (issubclass)(like, Newtype):  #124 (line in Coconut source)

                    return _coconut_tail_call_of(T.cast(T.Any, like))(func(()))  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut_match_check_2 = False  #124 (line in Coconut source)

        if not _coconut_match_check_2:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #125 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #125 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_68  #125 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_69  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_2 = True  #125 (line in Coconut source)
            if _coconut_match_check_2:  #125 (line in Coconut source)
                like = _coconut_match_set_name_like  #125 (line in Coconut source)
                func = _coconut_match_set_name_func  #125 (line in Coconut source)
                if (issubclass)(like, complex):  #125 (line in Coconut source)

                    return _coconut_tail_call_of(complex)(func(False), func(True))  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut_match_check_2 = False  #125 (line in Coconut source)

        if not _coconut_match_check_2:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #126 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_2 = True  #126 (line in Coconut source)
            if _coconut_match_check_2:  #126 (line in Coconut source)
                like = _coconut_match_set_name_like  #126 (line in Coconut source)
                if (issubclass)(like, Proxy):  #126 (line in Coconut source)

                    return _coconut_tail_call_of(Proxy)()  #126 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_2 = False  #126 (line in Coconut source)

        if not _coconut_match_check_2:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #127 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_2 = True  #127 (line in Coconut source)
            if _coconut_match_check_2:  #127 (line in Coconut source)
                like = _coconut_match_set_name_like  #127 (line in Coconut source)

                raise TypeError(f"tabulate needs a value to be like, rather than the type {like.__name__}")  #128 (line in Coconut source)



        if _coconut_match_check_2 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tabulate_type:', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)




def tabulated(like: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #131 (line in Coconut source)
    """
    tabulated :: (Representable f, Representable g) => Iso (Rep f -> a) (Rep g -> b) (f a) (g b)
    -- as an optic of Control.Lens
    """  #135 (line in Coconut source)
    return _coconut_lambda_partial(dimap, _coconut_partial(tabulate, like), _coconut_lambda_partial(fmap, lambda xs: _coconut_partial(index, xs)))  #136 (line in Coconut source)


# What a Representable functor can do by way of its positions, whether or not
#  it has the instances for it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulated)  #131 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def fmapRep(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #143 (line in Coconut source)
    """
    fmapRep :: Representable f => (a -> b) -> f a -> f b
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, _coconut_base_compose(_coconut_partial(index, xs), (func, 0, False)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapRep)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def pureRep(like: T.Any, x: T.Any) -> T.Any:  #150 (line in Coconut source)
    """
    pureRep :: Representable f => a -> f a
    -- pureRep(V2, 0) == V2(0, 0)
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(like, const(x))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pureRep)  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def bindRep(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #158 (line in Coconut source)
    """
    bindRep :: Representable f => f a -> (a -> f b) -> f b
    -- the diagonal: what's at each position of func's result for what's there
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, lambda position: index(func(index(xs, position)), position))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindRep)  #158 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def mfixRep(like: T.Any, func: _coconut.typing.Callable[[_coconut.typing.Callable[[], T.Any]], T.Any]) -> T.Any:  #166 (line in Coconut source)
    """
    mfixRep :: Representable f => (a -> f a) -> f a
    -- func gets a thunk (as with mfix) for what's at the position being worked out
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(like, lambda position: fix(lambda rec: index(func(rec), position)))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mfixRep)  #166 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def apRep(fs: T.Any, xs: T.Any) -> T.Any:  #174 (line in Coconut source)
    """
    apRep :: Representable f => f (a -> b) -> f a -> f b
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(mzipWithRep)((_coconut_back_pipe), fs, xs)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apRep)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def mzipWithRep(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #181 (line in Coconut source)
    """
    mzipWithRep :: Representable f => (a -> b -> c) -> f a -> f b -> f c
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, lambda position: func(index(xs, position), index(ys, position)))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mzipWithRep)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def mzipRep(xs: T.Any, ys: T.Any) -> T.Any:  #188 (line in Coconut source)
    """
    mzipRep :: Representable f => f a -> f b -> f (a, b)
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(mzipWithRep)((_coconut_comma_op), xs, ys)  #192 (line in Coconut source)


#: liftR2 :: Representable f => (a -> b -> c) -> f a -> f b -> f c
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mzipRep)  #188 (line in Coconut source)


liftR2 = mzipWithRep  #196 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def liftR3(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #199 (line in Coconut source)
    """
    liftR3 :: Representable f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, lambda position: func(index(xs, position), index(ys, position), index(zs, position)))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftR3)  #199 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def askRep(like: T.Any) -> T.Any:  #206 (line in Coconut source)
    """
    askRep :: Representable f => f (Rep f)
    -- each position at itself: askRep(V2) == V2("x", "y")
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(like, ident)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(askRep)  #206 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def localRep(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #214 (line in Coconut source)
    """
    localRep :: Representable f => (Rep f -> Rep f) -> f a -> f a
    -- rearranges a functor by where each position gets its value from
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, _coconut_base_compose(func, (_coconut_partial(index, xs), 0, False)))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localRep)  #214 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def distributeRep(xss: T.Any, like: T.Any=None) -> T.Any:  #222 (line in Coconut source)
    """
    distributeRep :: (Representable f, Functor w) => w (f a) -> f (w a)
    -- a functor of tables as a table of functors; like is only needed if
    --  xss is empty, or can't be folded
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(collectRep)(ident, xss, like)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distributeRep)  #222 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def collectRep(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any, like: T.Any=None) -> T.Any:  #231 (line in Coconut source)
    """
    collectRep :: (Representable f, Functor w) => (a -> f b) -> w a -> f (w b)
    """  #234 (line in Coconut source)
    tables = fmap(func, xs)  #235 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(like if like is not None else _any_of(tables), lambda position: fmap(_coconut_complex_partial(index, {1: position}, 2, ()), tables))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collectRep)  #231 (line in Coconut source)


def _any_of(xss: T.Any) -> T.Any:  #239 (line in Coconut source)
    """One of the functors in a functor of them."""  #240 (line in Coconut source)
    if callable(xss) or not (found := list(_coconut_iter_getitem(toList(xss), _coconut.slice(None, 1)))):  #241 (line in Coconut source)
        raise TypeError("distribute needs like=, a value of the functor inside, when there isn't one to look at")  #242 (line in Coconut source)
    return found[0]  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_of)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def duplicateRepBy(plus: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #246 (line in Coconut source)
    """
    duplicateRepBy :: Representable f => (Rep f -> Rep f -> Rep f) -> f a -> f (f a)
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(extendRepBy)(plus, ident, xs)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duplicateRepBy)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def extendRepBy(plus: _coconut.typing.Callable[[T.Any, T.Any], T.Any], func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #253 (line in Coconut source)
    """
    extendRepBy :: Representable f => (Rep f -> Rep f -> Rep f) -> (f a -> b) -> f a -> f b
    -- func of the whole table as seen from each position, where plus moves from one by another
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, lambda here: func(tabulate(xs, lambda offset: index(xs, plus(here, offset)))))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extendRepBy)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def extractRepBy(position: T.Any, xs: T.Any) -> T.Any:  #261 (line in Coconut source)
    """
    extractRepBy :: Representable f => Rep f -> f a -> a
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(index)(xs, position)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractRepBy)  #261 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def duplicateRep(xs: T.Any) -> T.Any:  #268 (line in Coconut source)
    """
    duplicateRep :: (Representable f, Monoid (Rep f)) => f a -> f (f a)
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(duplicateRepBy)(mappend, xs)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duplicateRep)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def extendRep(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #275 (line in Coconut source)
    """
    extendRep :: (Representable f, Monoid (Rep f)) => (f a -> b) -> f a -> f b
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(extendRepBy)(mappend, func, xs)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extendRep)  #275 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def extractRep(xs: T.Any) -> T.Any:  #282 (line in Coconut source)
    """
    extractRep :: (Representable f, Monoid (Rep f)) => f a -> a
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(index)(xs, mempty)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractRep)  #282 (line in Coconut source)


duplicatedRep = duplicateRep  #289 (line in Coconut source)
extendedRep = extendRep  #290 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def imapRep(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #293 (line in Coconut source)
    """
    imapRep :: Representable r => (Rep r -> a -> a') -> r a -> r a'
    -- imapRep((,), V2(1, 2)) == V2(("x", 1), ("y", 2))
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, lambda position: func(position, index(xs, position)))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapRep)  #293 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def ifoldMapRep(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #301 (line in Coconut source)
    """
    ifoldMapRep :: (Representable r, Foldable r, Monoid m) => (Rep r -> a -> m) -> r a -> m
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(ident, imapRep(func, xs))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldMapRep)  #301 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def itraverseRep(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #308 (line in Coconut source)
    """
    itraverseRep :: (Representable r, Traversable r, Applicative f) => (Rep r -> a -> f a') -> r a -> f (r a')
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)(imapRep(func, xs))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(itraverseRep)  #308 (line in Coconut source)


class Co(_coconut.collections.namedtuple("Co", ('unCo',)), Wrapper, Monadic[T.Any]):  #315 (line in Coconut source)
    """
    newtype Co f a = Co {unCo :: f a}
    -- a Representable functor as an Applicative, a Monad, a MonadReader
    --  whose environment is the position, and (if positions are a Monoid) a
    --  Comonad: liftA2((+), Co(V2(1, 2)), Co(V2(3, 4))) == Co(V2(4, 6))
    """  #321 (line in Coconut source)

    __slots__ = ()  #315 (line in Coconut source)
    _coconut_is_data = True  #315 (line in Coconut source)
    __match_args__ = ('unCo',)  #315 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #315 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #315 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #315 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #315 (line in Coconut source)
    def __eq__(self, other):  #315 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #315 (line in Coconut source)
    def __hash__(self):  #315 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #315 (line in Coconut source)
    if not TYPE_CHECKING:  #315 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #315 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #315 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #315 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #315 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #315 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unCo,) = _coconut.data_field_getters(1)  #315 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #315 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Co:  #323 (line in Coconut source)
        return Co(fmapRep(func, self.unCo))  #323 (line in Coconut source)

# (not static: only a value says which functor it is)

    def __pure__(self, x: T.Any) -> Co:  # type: ignore[override]  #326 (line in Coconut source)
        return Co(pureRep(self.unCo, x))  # type: ignore[override]  #326 (line in Coconut source)


    def __ap__(self, other: Co) -> Co:  #328 (line in Coconut source)
        return Co(apRep(self.unCo, other.unCo))  #328 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[T.Any], Co]) -> Co:  #330 (line in Coconut source)
        return Co(bindRep(self.unCo, lambda x: ((asTypeOf)(func(x), self)).unCo))  #330 (line in Coconut source)


    def __local__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Co:  #332 (line in Coconut source)
        return Co(localRep(func, self.unCo))  #332 (line in Coconut source)


    @_coconut_tco  #334 (line in Coconut source)
    def __extract__(self) -> T.Any:  #334 (line in Coconut source)
        return _coconut_tail_call_of(extractRep)(self.unCo)  #334 (line in Coconut source)


    def __extend__(self, func: _coconut.typing.Callable[[Co], T.Any]) -> Co:  #336 (line in Coconut source)
        return Co(extendRep(_coconut_base_compose(Co, (func, 0, False)), self.unCo))  #336 (line in Coconut source)


    def __lower__(self) -> T.Any:  #338 (line in Coconut source)
        return self.unCo  #338 (line in Coconut source)


    @_coconut_tco  #340 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #340 (line in Coconut source)
        return _coconut_tail_call_of(toList)(self.unCo)  #340 (line in Coconut source)


    @_coconut_tco  #342 (line in Coconut source)
    def __indexRep__(self, position: T.Any) -> T.Any:  #342 (line in Coconut source)
        return _coconut_tail_call_of(index)(self.unCo, position)  #342 (line in Coconut source)


    def __tabulate__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Co:  #344 (line in Coconut source)
        return Co(tabulate(self.unCo, func))  #344 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unCo',))  #344 (line in Coconut source)

unCo = ((lambda _coconut_obj: _coconut_obj.unCo) if TYPE_CHECKING else _coconut.operator.attrgetter("unCo"))  #347 (line in Coconut source)


__all__ = [  #350 (line in Coconut source)
    "Representable",  #351 (line in Coconut source)
    "pureRep",  #352 (line in Coconut source)
    "index",  #353 (line in Coconut source)
    "tabulate",  #354 (line in Coconut source)
    "tabulated",  #355 (line in Coconut source)
    "fmapRep",  #356 (line in Coconut source)
    "bindRep",  #357 (line in Coconut source)
    "mfixRep",  #358 (line in Coconut source)
    "apRep",  #359 (line in Coconut source)
    "mzipWithRep",  #360 (line in Coconut source)
    "mzipRep",  #361 (line in Coconut source)
    "liftR2",  #362 (line in Coconut source)
    "liftR3",  #363 (line in Coconut source)
    "askRep",  #364 (line in Coconut source)
    "localRep",  #365 (line in Coconut source)
    "distributeRep",  #366 (line in Coconut source)
    "collectRep",  #367 (line in Coconut source)
    "duplicateRepBy",  #368 (line in Coconut source)
    "extendRepBy",  #369 (line in Coconut source)
    "extractRepBy",  #370 (line in Coconut source)
    "duplicateRep",  #371 (line in Coconut source)
    "extendRep",  #372 (line in Coconut source)
    "extractRep",  #373 (line in Coconut source)
    "duplicatedRep",  #374 (line in Coconut source)
    "extendedRep",  #375 (line in Coconut source)
    "imapRep",  #376 (line in Coconut source)
    "ifoldMapRep",  #377 (line in Coconut source)
    "itraverseRep",  #378 (line in Coconut source)
    "Co",  #379 (line in Coconut source)
    "unCo"]  #380 (line in Coconut source)
