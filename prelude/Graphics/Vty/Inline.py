#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7a0e26ff

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Graphics/Vty/Inline.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Inline: colors and styles for text that's printed as usual,
rather than on a whole screen.

    putAttrChange_(output, foreColor(red) >>> applyStyle(bold))
    putStr("Stop!")
    putAttrChange_(output, defaultAll)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



from prelude.base.classes import liftIO  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import error  #13 (line in Coconut source)
from prelude.Control.Monad.State import State  #14 (line in Coconut source)
from prelude.Control.Monad.State import execState  #14 (line in Coconut source)
from prelude.Control.Monad.State import modify  #14 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #15 (line in Coconut source)
from prelude.Data.IORef import readIORef  #15 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Attr  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import FixedAttr  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import SetTo  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Style  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import currentAttr  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import defAttr  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import defaultStyleMask  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import withBackColor  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import withForeColor  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import withStyle  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import Color  #28 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import displayAttrDiffs  #29 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import fixDisplayAttr  #29 (line in Coconut source)
from prelude.Graphics.Vty.Output import Output  #30 (line in Coconut source)
from prelude.Graphics.Vty.Output import displayContext  #30 (line in Coconut source)
from prelude.Graphics.Vty.Output import limitAttrForDisplay  #30 (line in Coconut source)
from prelude.System.IO import hFlush  #31 (line in Coconut source)
from prelude.System.IO import stdout  #31 (line in Coconut source)


class InlineState(_coconut.NamedTuple("InlineState", [("inlineAttr", 'Attr'), ("inlineUrlsEnabled", 'bool')])):  #34 (line in Coconut source)
    """data InlineState = InlineState {inlineAttr :: Attr, inlineUrlsEnabled :: Bool}"""  #35 (line in Coconut source)


    #: type InlineM v = State InlineState v
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('inlineAttr', 'inlineUrlsEnabled')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        inlineAttr: Attr  #34 (line in Coconut source)
        inlineUrlsEnabled: bool  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inlineAttr, inlineUrlsEnabled,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inlineAttr', 'inlineUrlsEnabled'))  #34 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    InlineM = _coconut.TypeAliasType("InlineM", 'State[InlineState, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    InlineM = _coconut_type_alias('InlineM', 'State[InlineState, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #39 (line in Coconut source)



@_coconut_tco  #42 (line in Coconut source)
def _change(func: _coconut.typing.Callable[[Attr], Attr]) -> InlineM[Unit]:  #42 (line in Coconut source)
    return _coconut_tail_call_of(modify)(  #42 (line in Coconut source)
        lambda s: s._replace(inlineAttr=func(s.inlineAttr)))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change)  #42 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def backColor(color: Color) -> InlineM[Unit]:  #47 (line in Coconut source)
    """backColor :: Color -> InlineM ()"""  #48 (line in Coconut source)
    return _coconut_tail_call_of(_change)(_coconut_complex_partial(withBackColor, {1: color}, 2, ()))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backColor)  #47 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def foreColor(color: Color) -> InlineM[Unit]:  #52 (line in Coconut source)
    """foreColor :: Color -> InlineM ()"""  #53 (line in Coconut source)
    return _coconut_tail_call_of(_change)(_coconut_complex_partial(withForeColor, {1: color}, 2, ()))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foreColor)  #52 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def applyStyle(style: Style) -> InlineM[Unit]:  #57 (line in Coconut source)
    """applyStyle :: Style -> InlineM ()"""  #58 (line in Coconut source)
    return _coconut_tail_call_of(_change)(_coconut_complex_partial(withStyle, {1: style}, 2, ()))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyStyle)  #57 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def removeStyle(style: Style) -> InlineM[Unit]:  #62 (line in Coconut source)
    """removeStyle :: Style -> InlineM () -- after an applyStyle"""  #63 (line in Coconut source)
    return _coconut_tail_call_of(_change)(lambda attr: _without(style, attr))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeStyle)  #62 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _without(style: Style, attr: Attr) -> Attr:  #67 (line in Coconut source)
    _coconut_case_match_to_0 = attr.attrStyle  #68 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #69 (line in Coconut source)
    if TYPE_CHECKING:  #69 (line in Coconut source)
        _coconut_match_set_name_before = _coconut_sentinel  #69 (line in Coconut source)
        before = _coconut_sentinel  #69 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, SetTo):  #69 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, SetTo, 'SetTo', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #69 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_match_temp_0[0]  #69 (line in Coconut source)
            _coconut_case_match_check_0 = True  #69 (line in Coconut source)
    if _coconut_case_match_check_0:  #69 (line in Coconut source)
        before = _coconut_match_set_name_before  #69 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #69 (line in Coconut source)
        return _coconut_tail_call_of(attr._replace)(attrStyle=SetTo(before & ~style))  #69 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #70 (line in Coconut source)
        "Graphics.Vty.Inline: Cannot removeStyle if applyStyle never used.")  #71 (line in Coconut source)


#: defaultAll :: InlineM ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #67 (line in Coconut source)


defaultAll: InlineM[Unit] = _change(const(defAttr))  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


def _known(attr: Maybe[FixedAttr], default: bytes) -> (_coconut.typing.Tuple[bytes, FixedAttr]):  #79 (line in Coconut source)
    _coconut_case_match_to_1 = attr  #80 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #81 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #81 (line in Coconut source)
        _coconut_match_set_name_known = _coconut_sentinel  #81 (line in Coconut source)
        known = _coconut_sentinel  #81 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #81 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #81 (line in Coconut source)
            _coconut_match_set_name_known = _coconut_match_temp_1[0]  #81 (line in Coconut source)
            _coconut_case_match_check_1 = True  #81 (line in Coconut source)
    if _coconut_case_match_check_1:  #81 (line in Coconut source)
        known = _coconut_match_set_name_known  #81 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #81 (line in Coconut source)
        return (b"", known)  #81 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #82 (line in Coconut source)
        if TYPE_CHECKING:  #82 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #82 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #82 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #82 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #82 (line in Coconut source)
                _coconut_case_match_check_1 = True  #82 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #82 (line in Coconut source)
            return (default, FixedAttr(defaultStyleMask, Nothing(), Nothing(), Nothing()))  #83 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #80 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #80 (line in Coconut source)
                _coconut.match_already_handled()  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #80 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #80 (line in Coconut source)

    raise _coconut_MatchError('match attr:', _coconut_case_match_to_1)  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_known)  #79 (line in Coconut source)


@do  #87 (line in Coconut source)
async def _put_attr_change(output: Output, change: InlineM[Unit]) -> IO[Unit]:  #88 (line in Coconut source)
    context = await displayContext(output, await output.displayBounds)  #89 (line in Coconut source)
    state = await readIORef(output.assumedStateRef)  #90 (line in Coconut source)
    start, before = _known(state.prevFattr, context.writeDefaultAttr(False))  #91 (line in Coconut source)
    wanted = execState(change, InlineState(currentAttr, False))  #92 (line in Coconut source)
    limited = limitAttrForDisplay(output, wanted.inlineAttr)  #93 (line in Coconut source)
    after = fixDisplayAttr(before, limited)  #94 (line in Coconut source)
    changes = displayAttrDiffs(before, after)  #95 (line in Coconut source)
    await output.outputByteBuffer(  #96 (line in Coconut source)
        start + context.writeSetAttr(wanted.inlineUrlsEnabled, before, limited, changes))  #97 (line in Coconut source)
    await modifyIORef(output.assumedStateRef, _coconut.operator.methodcaller("_replace", prevFattr=Just(after)))  #99 (line in Coconut source)
    return context.inlineHack  #100 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_attr_change)  #87 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def putAttrChange(output: Output, change: InlineM[Unit]) -> IO[Unit]:  #103 (line in Coconut source)
    """putAttrChange :: MonadIO m => Output -> InlineM () -> m ()"""  #104 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_put_attr_change(output, change))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putAttrChange)  #103 (line in Coconut source)


@do  #108 (line in Coconut source)
async def _flushed(output: Output, change: InlineM[Unit]) -> IO[Unit]:  #109 (line in Coconut source)
    await hFlush(stdout)  #110 (line in Coconut source)
    await _put_attr_change(output, change)  #111 (line in Coconut source)
    return hFlush(stdout)  #112 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flushed)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def putAttrChange_(output: Output, change: InlineM[Unit]) -> IO[Unit]:  #115 (line in Coconut source)
    """putAttrChange_ :: MonadIO m => Output -> InlineM () -> m () -- after what stdout is still holding"""  #116 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_flushed(output, change))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putAttrChange_)  #115 (line in Coconut source)


__all__ = [  #120 (line in Coconut source)
    "InlineState",  #121 (line in Coconut source)
    "backColor",  #122 (line in Coconut source)
    "foreColor",  #123 (line in Coconut source)
    "applyStyle",  #124 (line in Coconut source)
    "removeStyle",  #125 (line in Coconut source)
    "defaultAll",  #126 (line in Coconut source)
    "putAttrChange",  #127 (line in Coconut source)
    "putAttrChange_",  #128 (line in Coconut source)
    "InlineM"]  #129 (line in Coconut source)
