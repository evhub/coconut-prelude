#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa5c0a642

# Compiled with Coconut version 3.4.0-post_dev22
# This file was compiled from ../../../prelude-source/Data/Functor/Rep.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Rep (the adjunctions package): Functors with a fixed set of
positions, which are the same as functions from a position (their Rep).

    data V2[A](x: A, y: A)
    deriving("Representable")(V2)

    index(V2(1, 2), "y") == 2
    tabulate(V2, len) == V2(1, 1)                           # len("x"), len("y")
    mzipWithRep((+), V2(1, 2), V2(10, 20)) == V2(11, 22)
    distribute([V2(1, 2), V2(3, 4)]) == V2([1, 3], [2, 4])

Instances: functions (whose positions are their arguments), Identity and the
other newtypes like it, such as Sum (whose one position is ()), complex
(False for the real part, and True for the imaginary one), Compose and
ReaderT of others (pairs), Product (Either), Cofree (tuples of positions, a
path from the root), IdentityT, Reverse, Backwards, TracedT, and Proxy; data
types with deriving("Representable"), by the names of their fields; and any type with the methods
__indexRep__(self, position) and __tabulate__(self, func).

What a function returns can't be seen from its arguments in tabulate,
pureRep, askRep, and mfixRep, so they take something to be like first: any
value of the functor, or its type if that's enough to know it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev22', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #26 (line in Coconut source)

from prelude.base.classes import Monadic  #28 (line in Coconut source)
from prelude.base.classes import asTypeOf  #28 (line in Coconut source)
from prelude.base.classes import fmap  #28 (line in Coconut source)
from prelude.base.classes import mappend  #28 (line in Coconut source)
from prelude.base.classes import mempty  #28 (line in Coconut source)
from prelude.base.foldable import foldMap  #29 (line in Coconut source)
from prelude.base.foldable import sequenceA  #29 (line in Coconut source)
from prelude.base.foldable import toList  #29 (line in Coconut source)
from prelude.base.instances import defines  #30 (line in Coconut source)
from prelude.base.instances import method  #30 (line in Coconut source)
from prelude.base.instances import noInstance  #30 (line in Coconut source)
from prelude.base.newtype import Newtype  #31 (line in Coconut source)
from prelude.base.newtype import Wrapper  #31 (line in Coconut source)
from prelude.base.types import Left  #32 (line in Coconut source)
from prelude.base.types import Right  #32 (line in Coconut source)
from prelude.Control.Applicative.Backwards import Backwards  #33 (line in Coconut source)
from prelude.Control.Comonad.Cofree import Cofree  #34 (line in Coconut source)
from prelude.Control.Comonad.Traced import TracedT  #35 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import IdentityT  #36 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #37 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #37 (line in Coconut source)
from prelude.Data.Function import fix  #38 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #39 (line in Coconut source)
from prelude.Data.Functor.Product import Pair  #40 (line in Coconut source)
from prelude.Data.Functor.Reverse import Reverse  #41 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #42 (line in Coconut source)
from prelude.Data.Proxy import Proxy  #43 (line in Coconut source)
from prelude.Data.Void import absurd  #44 (line in Coconut source)


if TYPE_CHECKING:  #47 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def index(xs: T.Any, position: T.Any) -> T.Any:  #47 (line in Coconut source)
        """
    index :: Representable f => f a -> Rep f -> a
    -- what's at a position
    """  #47 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    @_coconut_match_params('0 xs, position', {"xs": 'T.Any', "position": 'T.Any', "return": 'T.Any'})  #51 (line in Coconut source)
    def index(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)
        """
    index :: Representable f => f a -> Rep f -> a
    -- what's at a position
    """  #47 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #47 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #47 (line in Coconut source)
        while True:  #47 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #47 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)

            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #47 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #47 (line in Coconut source)
            if not _coconut_match_check_0:  #53 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
                if TYPE_CHECKING:  #53 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #53 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_sentinel  #53 (line in Coconut source)
                    xs = _coconut_sentinel  #53 (line in Coconut source)
                    position = _coconut_sentinel  #53 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #53 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #53 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_0  #53 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_match_temp_1  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #53 (line in Coconut source)
                    position = _coconut_match_set_name_position  #53 (line in Coconut source)
                    if (defines)(xs, "__indexRep__"):  #53 (line in Coconut source)

                        return _coconut_tail_call_of(method(xs, "__indexRep__"))(position)  #53 (line in Coconut source)
                    else:  #53 (line in Coconut source)
                        _coconut_match_check_0 = False  #53 (line in Coconut source)

            if not _coconut_match_check_0:  #54 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
                if TYPE_CHECKING:  #54 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #54 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #54 (line in Coconut source)
                    xs = _coconut_sentinel  #54 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #54 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], Newtype):  #54 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_args[0]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #54 (line in Coconut source)

                    return _coconut_tail_call_of(xs.unwrap)()  #54 (line in Coconut source)

            if not _coconut_match_check_0:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
                if TYPE_CHECKING:  #55 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #55 (line in Coconut source)
                    _coconut_match_set_name_z = _coconut_sentinel  #55 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_sentinel  #55 (line in Coconut source)
                    z = _coconut_sentinel  #55 (line in Coconut source)
                    position = _coconut_sentinel  #55 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("z" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("z")  #55 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #55 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, complex):  #55 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_2  #55 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_3  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    z = _coconut_match_set_name_z  #55 (line in Coconut source)
                    position = _coconut_match_set_name_position  #55 (line in Coconut source)

                    return z.imag if position else z.real  #55 (line in Coconut source)

            if not _coconut_match_check_0:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #56 (line in Coconut source)
                if TYPE_CHECKING:  #56 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #56 (line in Coconut source)
                    _coconut_match_set_name_xss = _coconut_sentinel  #56 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #56 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_sentinel  #56 (line in Coconut source)
                    xss = _coconut_sentinel  #56 (line in Coconut source)
                    i = _coconut_sentinel  #56 (line in Coconut source)
                    j = _coconut_sentinel  #56 (line in Coconut source)
                if _coconut_match_args_len == 2:  #56 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #56 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #56 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_4, Compose)) and ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #56 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Compose, 'Compose', 1)  #56 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_5[0]  #56 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_5[1]  #56 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #56 (line in Coconut source)
                            _coconut_match_set_name_xss = _coconut_match_temp_6[0]  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    xss = _coconut_match_set_name_xss  #56 (line in Coconut source)
                    i = _coconut_match_set_name_i  #56 (line in Coconut source)
                    j = _coconut_match_set_name_j  #56 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #56 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def index:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)

                    try:  #56 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #56 (line in Coconut source)
                    except _coconut.NameError:  #56 (line in Coconut source)
                        _coconut_tre_check_0 = False  #56 (line in Coconut source)
                    if _coconut_tre_check_0:  #56 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(index(xss, i), j)  #56 (line in Coconut source)
                        continue  #56 (line in Coconut source)
                    else:  #56 (line in Coconut source)
                        return _coconut_tail_call_of(index)(index(xss, i), j)  #56 (line in Coconut source)


            if not _coconut_match_check_0:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #57 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #57 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #57 (line in Coconut source)
                    xs = _coconut_sentinel  #57 (line in Coconut source)
                    i = _coconut_sentinel  #57 (line in Coconut source)
                if _coconut_match_args_len == 2:  #57 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #57 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_7, Pair)) and (_coconut.isinstance(_coconut_match_temp_8, Left)):  #57 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Pair, 'Pair', 2)  #57 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Left, 'Left', 1)  #57 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #57 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_9[0]  #57 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_10[0]  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #57 (line in Coconut source)
                    i = _coconut_match_set_name_i  #57 (line in Coconut source)

                    try:  #57 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #57 (line in Coconut source)
                    except _coconut.NameError:  #57 (line in Coconut source)
                        _coconut_tre_check_0 = False  #57 (line in Coconut source)
                    if _coconut_tre_check_0:  #57 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(xs, i)  #57 (line in Coconut source)
                        continue  #57 (line in Coconut source)
                    else:  #57 (line in Coconut source)
                        return _coconut_tail_call_of(index)(xs, i)  #57 (line in Coconut source)


            if not _coconut_match_check_0:  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
                if TYPE_CHECKING:  #58 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #58 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #58 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_sentinel  #58 (line in Coconut source)
                    xs = _coconut_sentinel  #58 (line in Coconut source)
                    i = _coconut_sentinel  #58 (line in Coconut source)
                if _coconut_match_args_len == 2:  #58 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #58 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #58 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_11, Pair)) and (_coconut.isinstance(_coconut_match_temp_12, Right)):  #58 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Pair, 'Pair', 2)  #58 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  #58 (line in Coconut source)
                        if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #58 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_13[1]  #58 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_14[0]  #58 (line in Coconut source)
                            if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                _coconut_match_check_0 = True  #58 (line in Coconut source)
                if _coconut_match_check_0:  #58 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #58 (line in Coconut source)
                    i = _coconut_match_set_name_i  #58 (line in Coconut source)

                    try:  #58 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #58 (line in Coconut source)
                    except _coconut.NameError:  #58 (line in Coconut source)
                        _coconut_tre_check_0 = False  #58 (line in Coconut source)
                    if _coconut_tre_check_0:  #58 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(xs, i)  #58 (line in Coconut source)
                        continue  #58 (line in Coconut source)
                    else:  #58 (line in Coconut source)
                        return _coconut_tail_call_of(index)(xs, i)  #58 (line in Coconut source)


            if not _coconut_match_check_0:  #59 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
                if TYPE_CHECKING:  #59 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #59 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #59 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_sentinel  #59 (line in Coconut source)
                    xs = _coconut_sentinel  #59 (line in Coconut source)
                    position = _coconut_sentinel  #59 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #59 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #59 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Reverse):  #59 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, Reverse, 'Reverse', 1)  #59 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_16  #59 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #59 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_17[0]  #59 (line in Coconut source)
                            if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                _coconut_match_check_0 = True  #59 (line in Coconut source)
                if _coconut_match_check_0:  #59 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #59 (line in Coconut source)
                    position = _coconut_match_set_name_position  #59 (line in Coconut source)

                    try:  #59 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #59 (line in Coconut source)
                    except _coconut.NameError:  #59 (line in Coconut source)
                        _coconut_tre_check_0 = False  #59 (line in Coconut source)
                    if _coconut_tre_check_0:  #59 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(xs, position)  #59 (line in Coconut source)
                        continue  #59 (line in Coconut source)
                    else:  #59 (line in Coconut source)
                        return _coconut_tail_call_of(index)(xs, position)  #59 (line in Coconut source)


            if not _coconut_match_check_0:  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
                if TYPE_CHECKING:  #60 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #60 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #60 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_sentinel  #60 (line in Coconut source)
                    xs = _coconut_sentinel  #60 (line in Coconut source)
                    position = _coconut_sentinel  #60 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #60 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #60 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Backwards):  #60 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Backwards, 'Backwards', 1)  #60 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_19  #60 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #60 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_20[0]  #60 (line in Coconut source)
                            if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                _coconut_match_check_0 = True  #60 (line in Coconut source)
                if _coconut_match_check_0:  #60 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #60 (line in Coconut source)
                    position = _coconut_match_set_name_position  #60 (line in Coconut source)

                    try:  #60 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #60 (line in Coconut source)
                    except _coconut.NameError:  #60 (line in Coconut source)
                        _coconut_tre_check_0 = False  #60 (line in Coconut source)
                    if _coconut_tre_check_0:  #60 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(xs, position)  #60 (line in Coconut source)
                        continue  #60 (line in Coconut source)
                    else:  #60 (line in Coconut source)
                        return _coconut_tail_call_of(index)(xs, position)  #60 (line in Coconut source)


            if not _coconut_match_check_0:  #61 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
                if TYPE_CHECKING:  #61 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #61 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #61 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_sentinel  #61 (line in Coconut source)
                    xs = _coconut_sentinel  #61 (line in Coconut source)
                    position = _coconut_sentinel  #61 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #61 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #61 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, IdentityT):  #61 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, IdentityT, 'IdentityT', 1)  #61 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_22  #61 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #61 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_23[0]  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_0 = True  #61 (line in Coconut source)
                if _coconut_match_check_0:  #61 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #61 (line in Coconut source)
                    position = _coconut_match_set_name_position  #61 (line in Coconut source)

                    try:  #61 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #61 (line in Coconut source)
                    except _coconut.NameError:  #61 (line in Coconut source)
                        _coconut_tre_check_0 = False  #61 (line in Coconut source)
                    if _coconut_tre_check_0:  #61 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(xs, position)  #61 (line in Coconut source)
                        continue  #61 (line in Coconut source)
                    else:  #61 (line in Coconut source)
                        return _coconut_tail_call_of(index)(xs, position)  #61 (line in Coconut source)


            if not _coconut_match_check_0:  #62 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #62 (line in Coconut source)
                if TYPE_CHECKING:  #62 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #62 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #62 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #62 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_sentinel  #62 (line in Coconut source)
                    m = _coconut_sentinel  #62 (line in Coconut source)
                    e = _coconut_sentinel  #62 (line in Coconut source)
                    position = _coconut_sentinel  #62 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #62 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], ReaderT):  #62 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_args[0]  #62 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[1]  #62 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2):  #62 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_24[0]  #62 (line in Coconut source)
                            _coconut_match_set_name_position = _coconut_match_temp_24[1]  #62 (line in Coconut source)
                            if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                _coconut_match_check_0 = True  #62 (line in Coconut source)
                if _coconut_match_check_0:  #62 (line in Coconut source)
                    m = _coconut_match_set_name_m  #62 (line in Coconut source)
                    e = _coconut_match_set_name_e  #62 (line in Coconut source)
                    position = _coconut_match_set_name_position  #62 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #62 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def index:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #62 (line in Coconut source)

                    try:  #62 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #62 (line in Coconut source)
                    except _coconut.NameError:  #62 (line in Coconut source)
                        _coconut_tre_check_0 = False  #62 (line in Coconut source)
                    if _coconut_tre_check_0:  #62 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(runReaderT(m, e), position)  #62 (line in Coconut source)
                        continue  #62 (line in Coconut source)
                    else:  #62 (line in Coconut source)
                        return _coconut_tail_call_of(index)(runReaderT(m, e), position)  #62 (line in Coconut source)


            if not _coconut_match_check_0:  #63 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
                if TYPE_CHECKING:  #63 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #63 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #63 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #63 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_sentinel  #63 (line in Coconut source)
                    w = _coconut_sentinel  #63 (line in Coconut source)
                    e = _coconut_sentinel  #63 (line in Coconut source)
                    position = _coconut_sentinel  #63 (line in Coconut source)
                if _coconut_match_args_len == 2:  #63 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #63 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #63 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_25, TracedT)) and ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2):  #63 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, TracedT, 'TracedT', 1)  #63 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_26[0]  #63 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_26[1]  #63 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #63 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_27[0]  #63 (line in Coconut source)
                            if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                _coconut_match_check_0 = True  #63 (line in Coconut source)
                if _coconut_match_check_0:  #63 (line in Coconut source)
                    w = _coconut_match_set_name_w  #63 (line in Coconut source)
                    e = _coconut_match_set_name_e  #63 (line in Coconut source)
                    position = _coconut_match_set_name_position  #63 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #63 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def index:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)

                    return _coconut_tail_call_of(index(w, position))(e)  #63 (line in Coconut source)

            if not _coconut_match_check_0:  #64 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
                if TYPE_CHECKING:  #64 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #64 (line in Coconut source)
                    w = _coconut_sentinel  #64 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("w" not in _coconut_match_kwargs):  #64 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], Cofree):  #64 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_args[0]  #64 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[1]  #64 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 0):  #64 (line in Coconut source)
                            if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                _coconut_match_check_0 = True  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)
                    w = _coconut_match_set_name_w  #64 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #64 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def index:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #64 (line in Coconut source)

                    return w.head  #64 (line in Coconut source)

            if not _coconut_match_check_0:  #65 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
                if TYPE_CHECKING:  #65 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #65 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_sentinel  #65 (line in Coconut source)
                    _coconut_match_set_name_steps = _coconut_sentinel  #65 (line in Coconut source)
                    w = _coconut_sentinel  #65 (line in Coconut source)
                    step = _coconut_sentinel  #65 (line in Coconut source)
                    steps = _coconut_sentinel  #65 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("w" not in _coconut_match_kwargs):  #65 (line in Coconut source)
                    if ((isinstance)(_coconut_match_args[0], Cofree)) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable))):  #65 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_args[0]  #65 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut.list(_coconut_match_args[1])  #65 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_29) >= 1:  #65 (line in Coconut source)
                            _coconut_match_set_name_step = _coconut_match_temp_29[0]  #65 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29[1:]  #65 (line in Coconut source)
                            _coconut_match_set_name_steps = _coconut_match_temp_30  #65 (line in Coconut source)
                            if not _coconut_match_kwargs:  #65 (line in Coconut source)
                                _coconut_match_check_0 = True  #65 (line in Coconut source)
                if _coconut_match_check_0:  #65 (line in Coconut source)
                    w = _coconut_match_set_name_w  #65 (line in Coconut source)
                    step = _coconut_match_set_name_step  #65 (line in Coconut source)
                    steps = _coconut_match_set_name_steps  #65 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #65 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def index:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #65 (line in Coconut source)

                    try:  #65 (line in Coconut source)
                        _coconut_tre_check_0 = index is _coconut_recursive_func_0  #65 (line in Coconut source)
                    except _coconut.NameError:  #65 (line in Coconut source)
                        _coconut_tre_check_0 = False  #65 (line in Coconut source)
                    if _coconut_tre_check_0:  #65 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(index(w.tail, step), tuple(steps))  #65 (line in Coconut source)
                        continue  #65 (line in Coconut source)
                    else:  #65 (line in Coconut source)
                        return _coconut_tail_call_of(index)(index(w.tail, step), tuple(steps))  #65 (line in Coconut source)


            if not _coconut_match_check_0:  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_sentinel  #66 (line in Coconut source)
                    position = _coconut_sentinel  #66 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #66 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #66 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Proxy):  #66 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, Proxy, 'Proxy', 1)  #66 (line in Coconut source)
                        _coconut_match_set_name_position = _coconut_match_temp_32  #66 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #66 (line in Coconut source)
                            if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                _coconut_match_check_0 = True  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)
                    position = _coconut_match_set_name_position  #66 (line in Coconut source)

                    return _coconut_tail_call_of(absurd)(position)  #66 (line in Coconut source)

            if not _coconut_match_check_0:  #67 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
                if TYPE_CHECKING:  #67 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #67 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_sentinel  #67 (line in Coconut source)
                    xs = _coconut_sentinel  #67 (line in Coconut source)
                    position = _coconut_sentinel  #67 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("position" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #67 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("position")  #67 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_34  #67 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut_match_temp_35  #67 (line in Coconut source)
                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                        _coconut_match_check_0 = True  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #67 (line in Coconut source)
                    position = _coconut_match_set_name_position  #67 (line in Coconut source)
                    if callable(xs):  #67 (line in Coconut source)

                        return _coconut_tail_call_of(xs)(position)  #67 (line in Coconut source)
                    else:  #67 (line in Coconut source)
                        _coconut_match_check_0 = False  #67 (line in Coconut source)

            if not _coconut_match_check_0:  #68 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
                if TYPE_CHECKING:  #68 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #68 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #68 (line in Coconut source)
                    xs = _coconut_sentinel  #68 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #68 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_args[0]  #68 (line in Coconut source)
                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                        _coconut_match_check_0 = True  #68 (line in Coconut source)
                if _coconut_match_check_0:  #68 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #68 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Representable", xs)  #68 (line in Coconut source)



            if _coconut_match_check_0 is False:  #47 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def index:', _coconut_match_args)  #47 (line in Coconut source)
            return None  #47 (line in Coconut source)

    _coconut_recursive_func_0 = index  #47 (line in Coconut source)



if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def tabulate(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #71 (line in Coconut source)
        """
    tabulate :: Representable f => (Rep f -> a) -> f a
    -- func at each position, in the same functor as like (or like itself, if it's a type)
    """  #71 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('0 like, func', {"like": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #75 (line in Coconut source)
    def tabulate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """
    tabulate :: Representable f => (Rep f -> a) -> f a
    -- func at each position, in the same functor as like (or like itself, if it's a type)
    """  #71 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        if TYPE_CHECKING:  #71 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #71 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #71 (line in Coconut source)
        if not _coconut_match_check_1:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #77 (line in Coconut source)
                like = _coconut_sentinel  #77 (line in Coconut source)
                func = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #77 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #77 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_36  #77 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_37  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                like = _coconut_match_set_name_like  #77 (line in Coconut source)
                func = _coconut_match_set_name_func  #77 (line in Coconut source)
                if (defines)(like, "__tabulate__") and not _is_unbound(like):  #77 (line in Coconut source)

                    return _coconut_tail_call_of(method(like, "__tabulate__"))(func)  #78 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut_match_check_1 = False  #77 (line in Coconut source)

        if not _coconut_match_check_1:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #79 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #79 (line in Coconut source)
                like = _coconut_sentinel  #79 (line in Coconut source)
                func = _coconut_sentinel  #79 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #79 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #79 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_38, type):  #79 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_38  #79 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_39  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_1 = True  #79 (line in Coconut source)
            if _coconut_match_check_1:  #79 (line in Coconut source)
                like = _coconut_match_set_name_like  #79 (line in Coconut source)
                func = _coconut_match_set_name_func  #79 (line in Coconut source)

                return _coconut_tail_call_of(_tabulate_type)(like, func)  #79 (line in Coconut source)

        if not _coconut_match_check_1:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #80 (line in Coconut source)
                like = _coconut_sentinel  #80 (line in Coconut source)
                func = _coconut_sentinel  #80 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #80 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #80 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_40, (Newtype, complex, Proxy)):  #80 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_40  #80 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_41  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_1 = True  #80 (line in Coconut source)
            if _coconut_match_check_1:  #80 (line in Coconut source)
                like = _coconut_match_set_name_like  #80 (line in Coconut source)
                func = _coconut_match_set_name_func  #80 (line in Coconut source)

                return _coconut_tail_call_of(_tabulate_type)(type(like), func)  #80 (line in Coconut source)

        if not _coconut_match_check_1:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #81 (line in Coconut source)
                _coconut_match_set_name_xss = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #81 (line in Coconut source)
                xss = _coconut_sentinel  #81 (line in Coconut source)
                func = _coconut_sentinel  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Compose):  #81 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, Compose, 'Compose', 1)  #81 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_43  #81 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #81 (line in Coconut source)
                        _coconut_match_set_name_xss = _coconut_match_temp_44[0]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                xss = _coconut_match_set_name_xss  #81 (line in Coconut source)
                func = _coconut_match_set_name_func  #81 (line in Coconut source)

                return _coconut_tail_call_of(Compose)(tabulate(xss, lambda i: tabulate(index(xss, i), lambda j: func((i, j)))))  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #83 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #83 (line in Coconut source)
                xs = _coconut_sentinel  #83 (line in Coconut source)
                ys = _coconut_sentinel  #83 (line in Coconut source)
                func = _coconut_sentinel  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Pair):  #83 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, Pair, 'Pair', 2)  #83 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_46  #83 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_47[0]  #83 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_47[1]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #83 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #83 (line in Coconut source)
                func = _coconut_match_set_name_func  #83 (line in Coconut source)

                return _coconut_tail_call_of(Pair)(tabulate(xs, _coconut_base_compose(Left, (func, 0, False))), tabulate(ys, _coconut_base_compose(Right, (func, 0, False))))  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #84 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #84 (line in Coconut source)
                xs = _coconut_sentinel  #84 (line in Coconut source)
                func = _coconut_sentinel  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #84 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Reverse):  #84 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_48, Reverse, 'Reverse', 1)  #84 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_49  #84 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_50[0]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #84 (line in Coconut source)
                func = _coconut_match_set_name_func  #84 (line in Coconut source)

                return _coconut_tail_call_of(Reverse)(tabulate(xs, func))  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #85 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #85 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #85 (line in Coconut source)
                xs = _coconut_sentinel  #85 (line in Coconut source)
                func = _coconut_sentinel  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Backwards):  #85 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_51, Backwards, 'Backwards', 1)  #85 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_52  #85 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_53[0]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #85 (line in Coconut source)
                func = _coconut_match_set_name_func  #85 (line in Coconut source)

                return _coconut_tail_call_of(Backwards)(tabulate(xs, func))  #85 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #86 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #86 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #86 (line in Coconut source)
                xs = _coconut_sentinel  #86 (line in Coconut source)
                func = _coconut_sentinel  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, IdentityT):  #86 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_54, IdentityT, 'IdentityT', 1)  #86 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_55  #86 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_56[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_1 = True  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #86 (line in Coconut source)
                func = _coconut_match_set_name_func  #86 (line in Coconut source)

                return _coconut_tail_call_of(IdentityT)(tabulate(xs, func))  #86 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #87 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #87 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #87 (line in Coconut source)
                like = _coconut_sentinel  #87 (line in Coconut source)
                func = _coconut_sentinel  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #87 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #87 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_57, ReaderT):  #87 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_57  #87 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_58  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_1 = True  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                like = _coconut_match_set_name_like  #87 (line in Coconut source)
                func = _coconut_match_set_name_func  #87 (line in Coconut source)

                return _coconut_tail_call_of(ReaderT)(lambda e: tabulate(runReaderT(like, e), lambda position: func((e, position))))  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #89 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #89 (line in Coconut source)
                w = _coconut_sentinel  #89 (line in Coconut source)
                func = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #89 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, TracedT):  #89 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_59, TracedT, 'TracedT', 1)  #89 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_60  #89 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_61[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                w = _coconut_match_set_name_w  #89 (line in Coconut source)
                func = _coconut_match_set_name_func  #89 (line in Coconut source)

                return _coconut_tail_call_of(TracedT)(tabulate(w, lambda position: lambda e: func((e, position))))  #89 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #90 (line in Coconut source)
                like = _coconut_sentinel  #90 (line in Coconut source)
                func = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #90 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #90 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_62, Cofree):  #90 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_62  #90 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_63  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                like = _coconut_match_set_name_like  #90 (line in Coconut source)
                func = _coconut_match_set_name_func  #90 (line in Coconut source)

                return _coconut_tail_call_of(Cofree.lazy)(func(()), lambda: tabulate(like.tail, lambda step: tabulate(like, lambda steps: func((step, *steps)))))  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #92 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #92 (line in Coconut source)
                like = _coconut_sentinel  #92 (line in Coconut source)
                func = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #92 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #92 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_64  #92 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_65  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                like = _coconut_match_set_name_like  #92 (line in Coconut source)
                func = _coconut_match_set_name_func  #92 (line in Coconut source)
                if callable(like):  #92 (line in Coconut source)

                    return func  #92 (line in Coconut source)
                else:  #92 (line in Coconut source)
                    _coconut_match_check_1 = False  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #93 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #93 (line in Coconut source)
                like = _coconut_sentinel  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                like = _coconut_match_set_name_like  #93 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Representable", like)  #93 (line in Coconut source)



        if _coconut_match_check_1 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def tabulate:', _coconut_match_args)  #71 (line in Coconut source)




def _is_unbound(like: T.Any) -> bool:  #96 (line in Coconut source)
    """Whether like is a type whose __tabulate__ needs one of its values."""  #97 (line in Coconut source)
    return (isinstance)(like, type) and not (isinstance)(vars(like).get("__tabulate__"), staticmethod)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_unbound)  #96 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def _tabulate_type(like: type, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #101 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('0 like, func', {"like": 'type', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #102 (line in Coconut source)
    def _tabulate_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        if TYPE_CHECKING:  #101 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #101 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #101 (line in Coconut source)
        if not _coconut_match_check_2:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #103 (line in Coconut source)
                like = _coconut_sentinel  #103 (line in Coconut source)
                func = _coconut_sentinel  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #103 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #103 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_66  #103 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_67  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_2 = True  #103 (line in Coconut source)
            if _coconut_match_check_2:  #103 (line in Coconut source)
                like = _coconut_match_set_name_like  #103 (line in Coconut source)
                func = _coconut_match_set_name_func  #103 (line in Coconut source)
                if (issubclass)(like, Newtype):  #103 (line in Coconut source)

                    return _coconut_tail_call_of(T.cast(T.Any, like))(func(()))  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut_match_check_2 = False  #103 (line in Coconut source)

        if not _coconut_match_check_2:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #104 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #104 (line in Coconut source)
                like = _coconut_sentinel  #104 (line in Coconut source)
                func = _coconut_sentinel  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #104 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #104 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_68  #104 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_69  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_2 = True  #104 (line in Coconut source)
            if _coconut_match_check_2:  #104 (line in Coconut source)
                like = _coconut_match_set_name_like  #104 (line in Coconut source)
                func = _coconut_match_set_name_func  #104 (line in Coconut source)
                if (issubclass)(like, complex):  #104 (line in Coconut source)

                    return _coconut_tail_call_of(complex)(func(False), func(True))  #104 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut_match_check_2 = False  #104 (line in Coconut source)

        if not _coconut_match_check_2:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #105 (line in Coconut source)
                like = _coconut_sentinel  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #105 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_2 = True  #105 (line in Coconut source)
            if _coconut_match_check_2:  #105 (line in Coconut source)
                like = _coconut_match_set_name_like  #105 (line in Coconut source)
                if (issubclass)(like, Proxy):  #105 (line in Coconut source)

                    return _coconut_tail_call_of(Proxy)()  #105 (line in Coconut source)
                else:  #105 (line in Coconut source)
                    _coconut_match_check_2 = False  #105 (line in Coconut source)

        if not _coconut_match_check_2:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #106 (line in Coconut source)
                like = _coconut_sentinel  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #106 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_args[0]  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_2 = True  #106 (line in Coconut source)
            if _coconut_match_check_2:  #106 (line in Coconut source)
                like = _coconut_match_set_name_like  #106 (line in Coconut source)

                raise TypeError(f"tabulate needs a value to be like, rather than the type {like.__name__}")  #107 (line in Coconut source)



        if _coconut_match_check_2 is False:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tabulate_type:', _coconut_match_args)  #101 (line in Coconut source)




def tabulated(like: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #110 (line in Coconut source)
    """
    tabulated :: (Representable f, Representable g) => Iso (Rep f -> a) (Rep g -> b) (f a) (g b)
    -- as an optic of Control.Lens
    """  #114 (line in Coconut source)
    return _coconut_lambda_partial(dimap, _coconut_partial(tabulate, like), _coconut_lambda_partial(fmap, lambda xs: _coconut_partial(index, xs)))  #115 (line in Coconut source)


# What a Representable functor can do by way of its positions, whether or not
#  it has the instances for it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulated)  #110 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def fmapRep(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #122 (line in Coconut source)
    """
    fmapRep :: Representable f => (a -> b) -> f a -> f b
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, _coconut_base_compose(_coconut_partial(index, xs), (func, 0, False)))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapRep)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def pureRep(like: T.Any, x: T.Any) -> T.Any:  #129 (line in Coconut source)
    """
    pureRep :: Representable f => a -> f a
    -- pureRep(V2, 0) == V2(0, 0)
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(like, const(x))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pureRep)  #129 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def bindRep(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #137 (line in Coconut source)
    """
    bindRep :: Representable f => f a -> (a -> f b) -> f b
    -- the diagonal: what's at each position of func's result for what's there
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, lambda position: index(func(index(xs, position)), position))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindRep)  #137 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def mfixRep(like: T.Any, func: _coconut.typing.Callable[[_coconut.typing.Callable[[], T.Any]], T.Any]) -> T.Any:  #145 (line in Coconut source)
    """
    mfixRep :: Representable f => (a -> f a) -> f a
    -- func gets a thunk (as with mfix) for what's at the position being worked out
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(like, lambda position: fix(lambda rec: index(func(rec), position)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mfixRep)  #145 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def apRep(fs: T.Any, xs: T.Any) -> T.Any:  #153 (line in Coconut source)
    """
    apRep :: Representable f => f (a -> b) -> f a -> f b
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(mzipWithRep)((_coconut_back_pipe), fs, xs)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apRep)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def mzipWithRep(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #160 (line in Coconut source)
    """
    mzipWithRep :: Representable f => (a -> b -> c) -> f a -> f b -> f c
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, lambda position: func(index(xs, position), index(ys, position)))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mzipWithRep)  #160 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def mzipRep(xs: T.Any, ys: T.Any) -> T.Any:  #167 (line in Coconut source)
    """
    mzipRep :: Representable f => f a -> f b -> f (a, b)
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(mzipWithRep)((_coconut_comma_op), xs, ys)  #171 (line in Coconut source)


#: liftR2 :: Representable f => (a -> b -> c) -> f a -> f b -> f c
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mzipRep)  #167 (line in Coconut source)


liftR2 = mzipWithRep  #175 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def liftR3(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #178 (line in Coconut source)
    """
    liftR3 :: Representable f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, lambda position: func(index(xs, position), index(ys, position), index(zs, position)))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftR3)  #178 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def askRep(like: T.Any) -> T.Any:  #185 (line in Coconut source)
    """
    askRep :: Representable f => f (Rep f)
    -- each position at itself: askRep(V2) == V2("x", "y")
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(like, ident)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(askRep)  #185 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def localRep(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #193 (line in Coconut source)
    """
    localRep :: Representable f => (Rep f -> Rep f) -> f a -> f a
    -- rearranges a functor by where each position gets its value from
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, _coconut_base_compose(func, (_coconut_partial(index, xs), 0, False)))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localRep)  #193 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def distributeRep(xss: T.Any, like: T.Any=None) -> T.Any:  #201 (line in Coconut source)
    """
    distributeRep :: (Representable f, Functor w) => w (f a) -> f (w a)
    -- a functor of tables as a table of functors; like is only needed if
    --  xss is empty, or can't be folded
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(collectRep)(ident, xss, like)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distributeRep)  #201 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def collectRep(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any, like: T.Any=None) -> T.Any:  #210 (line in Coconut source)
    """
    collectRep :: (Representable f, Functor w) => (a -> f b) -> w a -> f (w b)
    """  #213 (line in Coconut source)
    tables = fmap(func, xs)  #214 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(like if like is not None else _any_of(tables), lambda position: fmap(_coconut_complex_partial(index, {1: position}, 2, ()), tables))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collectRep)  #210 (line in Coconut source)


def _any_of(xss: T.Any) -> T.Any:  #218 (line in Coconut source)
    """One of the functors in a functor of them."""  #219 (line in Coconut source)
    if callable(xss) or not (found := list(_coconut_iter_getitem(toList(xss), _coconut.slice(None, 1)))):  #220 (line in Coconut source)
        raise TypeError("distribute needs like=, a value of the functor inside, when there isn't one to look at")  #221 (line in Coconut source)
    return found[0]  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_of)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def duplicateRepBy(plus: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #225 (line in Coconut source)
    """
    duplicateRepBy :: Representable f => (Rep f -> Rep f -> Rep f) -> f a -> f (f a)
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(extendRepBy)(plus, ident, xs)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duplicateRepBy)  #225 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def extendRepBy(plus: _coconut.typing.Callable[[T.Any, T.Any], T.Any], func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #232 (line in Coconut source)
    """
    extendRepBy :: Representable f => (Rep f -> Rep f -> Rep f) -> (f a -> b) -> f a -> f b
    -- func of the whole table as seen from each position, where plus moves from one by another
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, lambda here: func(tabulate(xs, lambda offset: index(xs, plus(here, offset)))))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extendRepBy)  #232 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def extractRepBy(position: T.Any, xs: T.Any) -> T.Any:  #240 (line in Coconut source)
    """
    extractRepBy :: Representable f => Rep f -> f a -> a
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(index)(xs, position)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractRepBy)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def duplicateRep(xs: T.Any) -> T.Any:  #247 (line in Coconut source)
    """
    duplicateRep :: (Representable f, Monoid (Rep f)) => f a -> f (f a)
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(duplicateRepBy)(mappend, xs)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duplicateRep)  #247 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def extendRep(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #254 (line in Coconut source)
    """
    extendRep :: (Representable f, Monoid (Rep f)) => (f a -> b) -> f a -> f b
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(extendRepBy)(mappend, func, xs)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extendRep)  #254 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def extractRep(xs: T.Any) -> T.Any:  #261 (line in Coconut source)
    """
    extractRep :: (Representable f, Monoid (Rep f)) => f a -> a
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(index)(xs, mempty)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractRep)  #261 (line in Coconut source)


duplicatedRep = duplicateRep  #268 (line in Coconut source)
extendedRep = extendRep  #269 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def imapRep(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #272 (line in Coconut source)
    """
    imapRep :: Representable r => (Rep r -> a -> a') -> r a -> r a'
    -- imapRep((,), V2(1, 2)) == V2(("x", 1), ("y", 2))
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(xs, lambda position: func(position, index(xs, position)))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapRep)  #272 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def ifoldMapRep(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #280 (line in Coconut source)
    """
    ifoldMapRep :: (Representable r, Foldable r, Monoid m) => (Rep r -> a -> m) -> r a -> m
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(ident, imapRep(func, xs))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldMapRep)  #280 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def itraverseRep(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any) -> T.Any:  #287 (line in Coconut source)
    """
    itraverseRep :: (Representable r, Traversable r, Applicative f) => (Rep r -> a -> f a') -> r a -> f (r a')
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)(imapRep(func, xs))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(itraverseRep)  #287 (line in Coconut source)


class Co(_coconut.collections.namedtuple("Co", ('unCo',)), Wrapper, Monadic[T.Any]):  #294 (line in Coconut source)
    """
    newtype Co f a = Co {unCo :: f a}
    -- a Representable functor as an Applicative, a Monad, a MonadReader
    --  whose environment is the position, and (if positions are a Monoid) a
    --  Comonad: liftA2((+), Co(V2(1, 2)), Co(V2(3, 4))) == Co(V2(4, 6))
    """  #300 (line in Coconut source)

    __slots__ = ()  #294 (line in Coconut source)
    _coconut_is_data = True  #294 (line in Coconut source)
    __match_args__ = ('unCo',)  #294 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #294 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #294 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #294 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #294 (line in Coconut source)
    def __eq__(self, other):  #294 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #294 (line in Coconut source)
    def __hash__(self):  #294 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #294 (line in Coconut source)
    if not TYPE_CHECKING:  #294 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #294 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #294 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #294 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #294 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #294 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unCo,) = _coconut.data_field_getters(1)  #294 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #294 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Co:  #302 (line in Coconut source)
        return Co(fmapRep(func, self.unCo))  #302 (line in Coconut source)

# (not static: only a value says which functor it is)

    def __pure__(self, x: T.Any) -> Co:  # type: ignore[override]  #305 (line in Coconut source)
        return Co(pureRep(self.unCo, x))  # type: ignore[override]  #305 (line in Coconut source)


    def __ap__(self, other: Co) -> Co:  #307 (line in Coconut source)
        return Co(apRep(self.unCo, other.unCo))  #307 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[T.Any], Co]) -> Co:  #309 (line in Coconut source)
        return Co(bindRep(self.unCo, lambda x: ((asTypeOf)(func(x), self)).unCo))  #309 (line in Coconut source)


    def __local__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Co:  #311 (line in Coconut source)
        return Co(localRep(func, self.unCo))  #311 (line in Coconut source)


    @_coconut_tco  #313 (line in Coconut source)
    def __extract__(self) -> T.Any:  #313 (line in Coconut source)
        return _coconut_tail_call_of(extractRep)(self.unCo)  #313 (line in Coconut source)


    def __extend__(self, func: _coconut.typing.Callable[[Co], T.Any]) -> Co:  #315 (line in Coconut source)
        return Co(extendRep(_coconut_base_compose(Co, (func, 0, False)), self.unCo))  #315 (line in Coconut source)


    def __lower__(self) -> T.Any:  #317 (line in Coconut source)
        return self.unCo  #317 (line in Coconut source)


    @_coconut_tco  #319 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #319 (line in Coconut source)
        return _coconut_tail_call_of(toList)(self.unCo)  #319 (line in Coconut source)


    @_coconut_tco  #321 (line in Coconut source)
    def __indexRep__(self, position: T.Any) -> T.Any:  #321 (line in Coconut source)
        return _coconut_tail_call_of(index)(self.unCo, position)  #321 (line in Coconut source)


    def __tabulate__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Co:  #323 (line in Coconut source)
        return Co(tabulate(self.unCo, func))  #323 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #323 (line in Coconut source)

unCo = ((lambda _coconut_obj: _coconut_obj.unCo) if TYPE_CHECKING else _coconut.operator.attrgetter("unCo"))  #326 (line in Coconut source)


__all__ = [  #329 (line in Coconut source)
    "pureRep",  #330 (line in Coconut source)
    "index",  #331 (line in Coconut source)
    "tabulate",  #332 (line in Coconut source)
    "tabulated",  #333 (line in Coconut source)
    "fmapRep",  #334 (line in Coconut source)
    "bindRep",  #335 (line in Coconut source)
    "mfixRep",  #336 (line in Coconut source)
    "apRep",  #337 (line in Coconut source)
    "mzipWithRep",  #338 (line in Coconut source)
    "mzipRep",  #339 (line in Coconut source)
    "liftR2",  #340 (line in Coconut source)
    "liftR3",  #341 (line in Coconut source)
    "askRep",  #342 (line in Coconut source)
    "localRep",  #343 (line in Coconut source)
    "distributeRep",  #344 (line in Coconut source)
    "collectRep",  #345 (line in Coconut source)
    "duplicateRepBy",  #346 (line in Coconut source)
    "extendRepBy",  #347 (line in Coconut source)
    "extractRepBy",  #348 (line in Coconut source)
    "duplicateRep",  #349 (line in Coconut source)
    "extendRep",  #350 (line in Coconut source)
    "extractRep",  #351 (line in Coconut source)
    "duplicatedRep",  #352 (line in Coconut source)
    "extendedRep",  #353 (line in Coconut source)
    "imapRep",  #354 (line in Coconut source)
    "ifoldMapRep",  #355 (line in Coconut source)
    "itraverseRep",  #356 (line in Coconut source)
    "Co",  #357 (line in Coconut source)
    "unCo"]  #358 (line in Coconut source)
